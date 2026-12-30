"""在与发行版对齐的 Robosuite 中验证 PickPlaceCan 和短回合回放。"""

from importlib import metadata
import json
from os import environ
from pathlib import Path
import sys

import mujoco
import numpy as np
import robosuite

from demo import check_action, check_episode


RELEASE = "1a8701b90c07c6595ace4af9935d7c5ebe1baed3"
STEPS = 6
CONTROL_HZ = 20
SEED = 108


def runtime_info():
    """确认共享包的发布版本和 Git 安装来源与实跑记录一致。"""
    package = metadata.distribution("robosuite")
    direct = json.loads(package.read_text("direct_url.json"))
    sha = direct["vcs_info"]["commit_id"]
    assert package.version == "1.5.0" and sha == RELEASE
    assert mujoco.__version__ == "3.2.6"
    return {"robosuite": package.version, "runtime_commit": sha, "mujoco": mujoco.__version__,
            "numpy": np.__version__, "python": sys.version.split()[0], "module": robosuite.__file__}


def make_environment():
    """按官方 make 入口构造无头罐体放置任务。"""
    return robosuite.make("PickPlaceCan", robots="Panda", initialization_noise=None,
                         has_renderer=False, has_offscreen_renderer=False, use_camera_obs=False,
                         use_object_obs=True, control_freq=CONTROL_HZ, horizon=STEPS, hard_reset=False)


def run_steps(env, actions):
    """逐拍检验动作和时间，保留可用于重放的完整仿真状态。"""
    lower, upper = env.action_spec
    samples, states = [], [env.sim.get_state().flatten().tolist()]
    start = env.sim.data.time
    for action in actions:
        observation, reward, done, _ = env.step(np.asarray(check_action(action, lower, upper)))
        assert all(np.isfinite(value).all() for value in observation.values())
        states.append(env.sim.get_state().flatten().tolist())
        samples.append({"time_s": float(env.sim.data.time - start), "reward": float(reward), "done": bool(done)})
    assert check_episode(samples) == STEPS and samples[-1]["done"]
    assert np.isfinite(states).all() and np.isclose(samples[-1]["time_s"], STEPS / CONTROL_HZ)
    return {"samples": samples, "states": states, "observation_keys": sorted(observation),
            "task_success": bool(env._check_success())}


def verify_replay(env, actions, original):
    """在同一个模型重置并恢复实跑初始状态，复播同一动作序列。"""
    env.reset()
    env.sim.set_state_from_flattened(np.asarray(original["states"][0]))
    env.sim.forward()
    replay = run_steps(env, actions)
    peak = float(np.max(np.abs(np.asarray(original["states"]) - replay["states"])))
    np.testing.assert_allclose(replay["states"], original["states"], atol=1e-5, rtol=0)
    assert replay["samples"] == original["samples"] and replay["task_success"] == original["task_success"]
    return peak


def verify_rejected_action(env):
    """确认畸形动作在调用环境 step 前被拒绝。"""
    lower, upper = env.action_spec
    original = env.sim.get_state().flatten()
    try:
        check_action(np.zeros(len(lower) + 1), lower, upper)
    except ValueError:
        np.testing.assert_array_equal(env.sim.get_state().flatten(), original)
        return
    raise AssertionError("wrong action dimension was accepted")


def execute(info, mode, output):
    """运行发行版官方任务或同初始状态的课程回放。"""
    env = make_environment()
    try:
        env.reset()
        lower, upper = env.action_spec
        actions = np.random.default_rng(SEED).uniform(-0.04, 0.04, (STEPS, len(lower)))
        trace = run_steps(env, actions)
        trace.update(actions=actions.tolist(), lower=lower.tolist(), upper=upper.tolist())
        info.update(task="PickPlaceCan", robot="Panda", steps=STEPS, action_dimension=len(lower),
                    control_hz=CONTROL_HZ, final_time_s=trace["samples"][-1]["time_s"],
                    task_success=trace["task_success"], state_dimension=len(trace["states"][0]), action_seed=SEED)
        if mode == "contract":
            info["replay_state_max_abs_error"] = verify_replay(env, actions, trace)
            verify_rejected_action(env)
            info["invalid_dimension_rejected"] = True
        (output / "trajectory.json").write_text(json.dumps(trace) + "\n")
    finally:
        env.close()


def main():
    """写入版本、本次验证指标和短轨迹。"""
    output = Path(environ["EW_RUN_DIR"])
    mode = sys.argv[1]
    info = runtime_info()
    if mode in {"official", "contract"}:
        execute(info, mode, output)
    elif mode != "env":
        raise ValueError(mode)
    (output / "result.json").write_text(json.dumps(info, indent=2) + "\n")
    print(json.dumps(info))


if __name__ == "__main__":
    main()
