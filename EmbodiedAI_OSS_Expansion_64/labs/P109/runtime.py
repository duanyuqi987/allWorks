"""在 RoboCasa v0.2 中验证可复现的无头抽屉任务。"""

from dataclasses import asdict
import json
from os import environ
from pathlib import Path
import subprocess
import sys

import mujoco
import numpy as np
import robocasa
import robosuite

from demo import SceneKey, compare_scene


RELEASE = "756598a5be52e052339bb2d957426e39015c2afb"
SEED = 109
STEPS = 6
CONTROL_HZ = 20


def runtime_info():
    """验证 editable RoboCasa 的 Git 提交和相关物理引擎版本。"""
    module = Path(robocasa.__file__).resolve()
    installed = module.parents[1]
    sha = subprocess.check_output(["git", "-C", str(installed), "rev-parse", "HEAD"], text=True).strip()
    assert robocasa.__version__ == "0.2.0" and sha == RELEASE
    assert robosuite.__version__ == "1.5.0" and mujoco.__version__ == "3.2.6"
    return {"robocasa": robocasa.__version__, "runtime_commit": sha, "module": str(module),
            "robosuite": robosuite.__version__, "mujoco": mujoco.__version__, "python": sys.version.split()[0]}


def make_environment():
    """按官方环境注册入口选择固定布局、风格及默认移动臂。"""
    return robosuite.make("OpenDrawer", robots="PandaOmron", seed=SEED, layout_ids=[0], style_ids=[0],
                         initialization_noise=None,
                         generative_textures=None, randomize_cameras=False, has_renderer=False,
                         has_offscreen_renderer=False, use_camera_obs=False, use_object_obs=True,
                         control_freq=CONTROL_HZ, horizon=STEPS, ignore_done=False, hard_reset=False)


def step_environment(env):
    """记录六拍仿真时间、奖励、终止状态和关节坐标。"""
    start = env.sim.data.time
    lower, upper = env.action_spec
    action = np.zeros_like(lower)
    assert np.all(lower <= action) and np.all(action <= upper)
    start_drawer = env.drawer.get_door_state(env=env)
    samples, states = [], [env.sim.data.qpos.copy().tolist()]
    for _ in range(STEPS):
        obs, reward, done, _ = env.step(action)
        assert all(np.isfinite(value).all() for value in obs.values())
        samples.append({"time_s": float(env.sim.data.time - start), "reward": float(reward), "done": bool(done)})
        states.append(env.sim.data.qpos.copy().tolist())
    assert np.isfinite(states).all() and np.isclose(samples[-1]["time_s"], STEPS / CONTROL_HZ)
    assert all(left["time_s"] < right["time_s"] for left, right in zip(samples, samples[1:]))
    assert all(np.isfinite(sample["reward"]) for sample in samples) and samples[-1]["done"]
    final_drawer = env.drawer.get_door_state(env=env)
    return {"samples": samples, "qpos": states, "action": action.tolist(), "action_dimension": len(action),
            "observation_keys": sorted(obs), "task_success": bool(env._check_success()),
            "initial_drawer_open_fraction": {name: float(value) for name, value in start_drawer.items()},
            "final_drawer_open_fraction": {name: float(value) for name, value in final_drawer.items()}}


def measure_episode():
    """从同一公开任务入口生成场景，读出语言指令和状态。"""
    env = make_environment()
    try:
        env.reset()
        key = SceneKey(int(env.layout_id), int(env.style_id), SEED, env.get_ep_meta()["lang"])
        assert key.layout_id == key.style_id == 0
        return key, step_environment(env)
    finally:
        env.close()


def compare_replay(key, trace):
    """用同种子重新构造场景，对照所记录的语言与关节序列。"""
    replay_key, replay = measure_episode()
    compare_scene(key, replay_key)
    assert trace["samples"] == replay["samples"] and trace["task_success"] == replay["task_success"]
    np.testing.assert_allclose(trace["qpos"], replay["qpos"], atol=1e-7, rtol=0)
    return float(np.max(np.abs(np.asarray(trace["qpos"]) - replay["qpos"])))


def main():
    """写入版本、本次任务及短步进指标。"""
    output = Path(environ["EW_RUN_DIR"])
    mode = sys.argv[1]
    info = runtime_info()
    if mode in {"official", "contract"}:
        key, trace = measure_episode()
        info.update(task="OpenDrawer", robot="PandaOmron", scene=asdict(key), steps=STEPS,
                    action_dimension=trace["action_dimension"], final_time_s=trace["samples"][-1]["time_s"],
                    control_hz=CONTROL_HZ, task_success=trace["task_success"],
                    state_dimension=len(trace["qpos"][0]), drawer_open_fraction=trace["final_drawer_open_fraction"])
        if mode == "contract":
            info["replay_qpos_max_abs_error"] = compare_replay(key, trace)
        (output / "trajectory.json").write_text(json.dumps(trace) + "\n")
    elif mode != "env":
        raise ValueError(mode)
    (output / "result.json").write_text(json.dumps(info, indent=2) + "\n")
    print(json.dumps(info))


if __name__ == "__main__":
    main()
