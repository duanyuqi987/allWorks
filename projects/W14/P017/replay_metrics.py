"""对比独立进程使用同一检查点与种子的 CUDA 回放。"""

import json
from pathlib import Path
import sys

import numpy as np


def compare_trajectories(first, second):
    """逐步核对状态、动作、奖励和重置，并确认关节确实运动。"""
    assert first["checkpoint"] == second["checkpoint"]
    assert first["observation_device"] == second["observation_device"] == "cuda:0"
    assert first["steps"] == second["steps"] == 20
    assert first["envs"] == second["envs"] == 2
    assert first["gpu_dynamics"] and second["gpu_dynamics"]
    left, right = first["trajectory"], second["trajectory"]
    assert len(left) == len(right) == 20
    differences = {}
    for key in ("observation", "action", "reward", "joint_position", "done"):
        values = np.array([step[key] for step in left])
        repeat = np.array([step[key] for step in right])
        np.testing.assert_allclose(values, repeat, rtol=0, atol=0 if key == "done" else 1e-6)
        differences[key] = float(np.max(np.abs(values - repeat)))
    assert np.ptp([step["joint_position"] for step in left], axis=0).max() > 0.0
    return summarize(first, differences)


def summarize(first, differences):
    """把回放轨迹整理成报告可引用的采样和重置指标。"""
    first_trace = first["trajectory"]
    resets = sum(sum(step["done"]) for step in first_trace)
    assert resets > 0, "未观测到回合重置"
    return {
        "seed": 42, "device": first["observation_device"], "gpu_dynamics": first["gpu_dynamics"],
        "environments": first["envs"], "steps_per_environment": first["steps"], "reset_count": resets,
        "reward_sum": sum(sum(step["reward"]) for step in first_trace),
        "independent_runs": 2, "max_absolute_difference": differences,
        "absolute_tolerance": 1e-6,
    }


if __name__ == "__main__":
    run_dir = Path(sys.argv[1])
    first_run = json.loads((run_dir / "first.json").read_text(encoding="utf-8"))
    second_run = json.loads((run_dir / "second.json").read_text(encoding="utf-8"))
    payload = json.dumps(compare_trajectories(first_run, second_run), indent=2, allow_nan=False)
    (run_dir / "metrics.json").write_text(payload + "\n", encoding="utf-8")
    print(payload, flush=True)
