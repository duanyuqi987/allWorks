"""用官方 Control Suite 的 cartpole/balance 校验任务协议与固定种子回放。"""

import argparse
from importlib.metadata import version
import json
import math
from pathlib import Path
from time import perf_counter

from dm_control import suite
import mujoco
import numpy as np


TIME_LIMIT_S = 0.20
SEED = 42


def create_environment(seed):
    """创建官方平衡任务，初始状态由指定随机种子生成。"""
    return suite.load("cartpole", "balance", task_kwargs={"random": seed, "time_limit": TIME_LIMIT_S})


def step_checked(environment, action):
    """按官方动作规格校验形状、有限性和上下界，再调用任务步进。"""
    spec = environment.action_spec()
    value = np.asarray(action, dtype=spec.dtype)
    if not np.isfinite(value).all():
        raise ValueError("动作必须是有限值")
    spec.validate(value)
    return environment.step(value)


def timestep_sample(environment, timestep):
    """立即复制当前观察和广义坐标，保留供后续回放比较的数值。"""
    return {
        "step_type": timestep.step_type.name,
        "time_s": float(environment.physics.data.time),
        "reward": None if timestep.reward is None else float(timestep.reward),
        "discount": None if timestep.discount is None else float(timestep.discount),
        "observation": {name: value.tolist() for name, value in timestep.observation.items()},
        "qpos": environment.physics.data.qpos.tolist(),
    }


def execute_episode(environment, actions):
    """重置并使用固定开环动作推进，返回全程样本和耗时。"""
    start = perf_counter()
    trace = [timestep_sample(environment, environment.reset())]
    for action in actions:
        timestep = step_checked(environment, action)
        trace.append(timestep_sample(environment, timestep))
        if timestep.last():
            break
    return trace, perf_counter() - start


def assert_episode(trace, expected_steps):
    """核对时间上限、步类型、奖励范围和截断折扣。"""
    if len(trace) != expected_steps + 1 or trace[0]["step_type"] != "FIRST" or trace[-1]["step_type"] != "LAST":
        raise AssertionError(f"时间上限或步类型异常：{len(trace)} 个样本")
    if trace[0]["reward"] is not None or trace[0]["discount"] is not None:
        raise AssertionError("FIRST 的奖励和折扣应为空")
    if trace[-1]["discount"] != 1.0 or any(not 0.0 <= row["reward"] <= 1.0 for row in trace[1:]):
        raise AssertionError("奖励范围或时间上限的截断折扣异常")
    if any(row["step_type"] != "MID" for row in trace[1:-1]):
        raise AssertionError("时间上限之前应为 MID")


def describe_environment(environment):
    """把任务动作、观察与仿真时步转换为可写入 JSON 的值。"""
    action = environment.action_spec()
    return {
        "physics_timestep_s": environment.physics.timestep(),
        "control_timestep_s": environment.control_timestep(),
        "observation_spec": {
            name: {"shape": spec.shape, "dtype": str(spec.dtype)}
            for name, spec in environment.observation_spec().items()
        },
        "action_spec": {"shape": action.shape, "dtype": str(action.dtype),
                        "minimum": action.minimum.tolist(), "maximum": action.maximum.tolist()},
    }


def measure_replay():
    """比较同种子复跑、异种子初态与全零控制这三个对照。"""
    environment = create_environment(SEED)
    expected_steps = round(TIME_LIMIT_S / environment.control_timestep())
    actions = [[0.35 * math.sin(0.35 * index)] for index in range(expected_steps + 2)]
    reference, elapsed_s = execute_episode(environment, actions)
    repeated, _ = execute_episode(create_environment(SEED), actions)
    changed, _ = execute_episode(create_environment(SEED + 1), actions)
    zero, _ = execute_episode(create_environment(SEED), [[0.0]] * len(actions))
    assert_episode(reference, expected_steps)
    start_delta = np.max(np.abs(np.asarray(reference[0]["qpos"]) - np.asarray(changed[0]["qpos"])))
    control_delta = np.max(np.abs(np.asarray(reference[-1]["qpos"]) - np.asarray(zero[-1]["qpos"])))
    if reference != repeated or start_delta <= 1e-9 or control_delta <= 1e-9:
        raise AssertionError("同种子逐帧比较、异种子或全零动作对照异常")
    metrics = {"level": "L1", "domain": "cartpole", "task": "balance", "seed": SEED,
               "sdk": version("dm-control"), "engine": mujoco.mj_versionString(), **describe_environment(environment),
               "steps": expected_steps, "last_time_s": reference[-1]["time_s"],
               "last_step_type": reference[-1]["step_type"], "last_discount": reference[-1]["discount"],
               "reward_sum": sum(row["reward"] for row in reference[1:]), "wall_s": elapsed_s,
               "same_seed_trace_equal": True, "different_seed_initial_qpos_max_delta": float(start_delta),
               "zero_action_final_qpos_max_delta": float(control_delta)}
    traces = {"actions": actions[:expected_steps], "reference": reference, "repeated": repeated,
              "other_seed": changed, "zero_action": zero}
    return metrics, traces


def main():
    """执行官方任务实验，输出动作、四组轨迹与汇总指标。"""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    metrics, traces = measure_replay()
    for name, payload in (("metrics.json", metrics), ("episode_traces.json", traces)):
        (args.output / name).write_text(json.dumps(payload, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    print(json.dumps(metrics, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
