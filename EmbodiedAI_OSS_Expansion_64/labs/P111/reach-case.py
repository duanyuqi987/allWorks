#!/usr/bin/env python3
"""在官方 FetchReach 上核对目标条件观察、奖励和时间上限。"""

import argparse
import json
import os
from pathlib import Path

import gymnasium as gym
import gymnasium_robotics
import numpy as np


def rollout(seed, active):
    """执行一个 50 步回合，保存首尾误差与终止类型。"""
    gym.register_envs(gymnasium_robotics)
    env = gym.make("FetchReach-v4")
    try:
        observation, _ = env.reset(seed=seed)
        initial = np.asarray(observation["desired_goal"] - observation["achieved_goal"])
        for step in range(50):
            action = np.zeros(4, dtype=env.action_space.dtype)
            if active:
                delta = observation["desired_goal"] - observation["achieved_goal"]
                action[:3] = np.clip(7.0 * delta, -1.0, 1.0)
            observation, reward, terminated, truncated, info = env.step(action)
            expected = env.unwrapped.compute_reward(observation["achieved_goal"], observation["desired_goal"], info)
            assert reward == expected and np.isfinite(observation["observation"]).all()
            if terminated or truncated:
                break
        final = np.linalg.norm(observation["desired_goal"] - observation["achieved_goal"])
        return dict(initial_distance=float(np.linalg.norm(initial)), final_distance=float(final),
                    steps=step + 1, reward=float(reward), terminated=bool(terminated),
                    truncated=bool(truncated), success=bool(info["is_success"]))
    finally:
        env.close()


def main():
    """官方用例验证接口，课程对照另行验证朝目标运动和种子一致性。"""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--active", action="store_true")
    args = parser.parse_args()
    result = rollout(7, args.active)
    assert result["steps"] == 50 and result["truncated"] and not result["terminated"]
    if args.active:
        assert result == rollout(7, True) and result["success"]
        assert result["initial_distance"] != rollout(41, True)["initial_distance"]
        assert result["final_distance"] < rollout(7, False)["final_distance"]
    out = json.dumps(result, ensure_ascii=False)
    (Path(os.environ["EW_RUN_DIR"]) / "metrics.json").write_text(out + "\n")
    print(out)


if __name__ == "__main__":
    main()
