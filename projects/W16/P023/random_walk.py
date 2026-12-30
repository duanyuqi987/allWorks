"""运行上游 h1hand-walk-v0 随机动作示例的限步离屏版本。"""

import json
import os
from pathlib import Path

import cv2
import gymnasium as gym
import humanoid_bench  # noqa: F401  注册 Gymnasium 环境。
import numpy as np


ENVIRONMENT = "h1hand-walk-v0"


def check_truncation():
    """用 Gymnasium 时间边界验证第二步的截断标记。"""
    env = gym.make(ENVIRONMENT, max_episode_steps=2)
    try:
        env.reset(seed=42)
        action = np.zeros(env.action_space.shape, dtype=env.action_space.dtype)
        assert env.step(action)[3] is False
        assert env.step(action)[3] is True
    finally:
        env.close()


def rollout(env):
    """复现随机动作推进，并返回帧、步数和回报。"""
    observation, _ = env.reset(seed=42)
    env.action_space.seed(42)
    assert env.observation_space.shape == observation.shape
    reward_sum = 0.0
    resets = 0
    for _ in range(32):
        observation, reward, terminated, truncated, _ = env.step(env.action_space.sample())
        assert np.isfinite(reward) and np.isfinite(observation).all()
        reward_sum += reward
        if terminated or truncated:
            observation, _ = env.reset()
            resets += 1
    return env.render(), reward_sum, resets


def main():
    """写实际离屏帧与模拟指标，并校验时间边界。"""
    env = gym.make(ENVIRONMENT, render_mode="rgb_array")
    try:
        frame, total_reward, resets = rollout(env)
        assert frame.ndim == 3 and frame.shape[-1] == 3 and frame.std() > 0
        check_truncation()
        output = Path(os.environ["EW_RUN_DIR"])
        assert cv2.imwrite(str(output / "frame.png"), cv2.cvtColor(frame, cv2.COLOR_RGB2BGR))
        result = json.dumps({
            "environment": ENVIRONMENT, "steps": 32, "resets": resets,
            "frame_shape": frame.shape, "reward_sum": total_reward,
            "action_shape": env.action_space.shape, "truncation_after_step": 2,
        })
        (output / "metrics.json").write_text(result + "\n")
        print(result)
    finally:
        env.close()


if __name__ == "__main__":
    main()
