#!/usr/bin/env python3
"""在原版 PickCube 仿真中执行一次官方 Panda 规划解。"""

import json
import os
from pathlib import Path

import gymnasium as gym
import h5py
import mani_skill.envs
from mani_skill.examples.motionplanning.panda.solutions.pick_cube import solve
from mani_skill.utils.gym_utils import find_max_episode_steps_value
from mani_skill.utils.wrappers import RecordEpisode


def record_solution(output):
    """执行官方抓取规划并由上游记录器保存实际动作与状态。"""
    base = gym.make("PickCube-v1", control_mode="pd_joint_pos", obs_mode="state",
                    sim_backend="cpu", render_backend="none")
    env = RecordEpisode(base, str(output), trajectory_name="pick-cube", save_video=False,
                        save_on_reset=False, source_type="motionplanning")
    try:
        result = solve(env, seed=0, debug=False, vis=False)
        assert result != -1, "官方规划器未找到动作序列"
        _, _, terminated, truncated, info = result
        assert bool(info["success"].item()), "轨迹结束后未满足任务成功条件"
        goal_delta = base.unwrapped.goal_site.pose.p - base.unwrapped.cube.pose.p
        distance = float(goal_delta.norm().item())
        assert distance <= base.unwrapped.goal_thresh
        env.flush_trajectory()
        return {"seed": 0, "success": True, "steps": int(info["elapsed_steps"].item()),
                "terminated": bool(terminated.item()), "truncated": bool(truncated.item()),
                "default_horizon": find_max_episode_steps_value(base), "goal_distance_m": distance}
    finally:
        env.close()


def check_recording(output, steps):
    """回读 HDF5，核对动作长度并测量盒子的实际抬升。"""
    with h5py.File(output / "pick-cube.h5", "r") as stream:
        trajectory = stream["traj_0"]
        actions = trajectory["actions"]
        cube_z = trajectory["env_states"]["actors"]["cube"][:, 2]
        assert actions.shape == (steps, 8) and len(cube_z) == steps + 1
        lift = float(cube_z.max() - cube_z[0])
        assert lift > 0.02
    return {"actions_shape": [steps, 8], "peak_lift_m": lift}


def main():
    """输出任务、时间限制及记录校验的指标。"""
    run = Path(os.environ["EW_RUN_DIR"])
    output = run / "trajectory"
    metrics = record_solution(output)
    metrics.update(check_recording(output, metrics["steps"]))
    text = json.dumps(metrics, indent=2)
    (run / "metrics.json").write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
