#!/usr/bin/env python3
"""检查单环境 PickCube 的重置、随机步进与 RGB-D 输出。"""

import argparse
from contextlib import nullcontext
import json
import os
from pathlib import Path

import gymnasium as gym
import mani_skill.envs
import numpy as np
from PIL import Image
import torch

from software_backend import software_backend


def check_reset(env, seed):
    """同一随机种子重置两次，核对原生 PhysX 状态。"""
    env.reset(seed=seed)
    initial = env.unwrapped.get_state().clone()
    observation, _ = env.reset(seed=seed)
    torch.testing.assert_close(env.unwrapped.get_state(), initial)
    assert initial.shape[0] == 1 and torch.isfinite(initial).all()
    env.action_space.seed(seed)
    return observation, initial


def capture_rgbd(observation, output):
    """检查真实相机张量、标定参数和正深度，保存 RGB 帧。"""
    images = observation["sensor_data"]["base_camera"]
    calibration = observation["sensor_param"]["base_camera"]
    rgb = images["rgb"].cpu().numpy()[0]
    depth = images["depth"].cpu().numpy()[0]
    intrinsic = calibration["intrinsic_cv"].cpu().numpy()[0]
    extrinsic = calibration["extrinsic_cv"].cpu().numpy()[0]
    assert rgb.shape == (128, 128, 3) and rgb.dtype == np.uint8 and np.ptp(rgb) > 0
    assert depth.shape == (128, 128, 1) and depth.dtype == np.int16 and np.isfinite(depth).all()
    positive = depth[depth > 0]
    assert positive.size > 0 and np.isfinite(intrinsic).all() and np.isfinite(extrinsic).all()
    assert intrinsic.shape == (3, 3) and intrinsic[0, 0] > 0 and extrinsic.shape == (3, 4)
    Image.fromarray(rgb).save(output)
    return {"rgb_shape": list(rgb.shape), "positive_depth_px": int(positive.size),
            "median_depth_mm": float(np.median(positive))}


def step_policy(env, steps):
    """对官方动作空间采样，并记录短时序回报和任务结果。"""
    rewards = []
    for _ in range(steps):
        action = env.action_space.sample()
        assert env.action_space.contains(action)
        observation, reward, terminated, truncated, info = env.step(action)
        rewards.append(float(reward.item()))
        assert torch.isfinite(reward).all()
        if bool(terminated.item() or truncated.item()):
            break
    return observation, rewards, bool(info["success"].item()), bool(truncated.item())


def check_motion(env, initial):
    """要求实际状态变化，并验证固定拓扑下能恢复原始状态。"""
    state = env.unwrapped.get_state()
    assert torch.isfinite(state).all()
    state_delta = float(torch.linalg.vector_norm(state - initial))
    assert state_delta > 1e-4
    env.unwrapped.set_state(initial)
    torch.testing.assert_close(env.unwrapped.get_state(), initial, atol=1e-6, rtol=1e-6)
    return state_delta


def collect_metrics(env, args, output):
    """从同一短步进记录初末观测、回报与恢复断言。"""
    initial_obs, initial_state = check_reset(env, args.seed)
    first = capture_rgbd(initial_obs, output / "initial.png") if args.rgbd else None
    final_obs, rewards, success, truncated = step_policy(env, args.steps)
    final = capture_rgbd(final_obs, output / "final.png") if args.rgbd else None
    if not args.rgbd:
        assert final_obs.shape[0] == 1 and torch.isfinite(final_obs).all()
    return {"steps": len(rewards), "seed": args.seed, "return": sum(rewards),
            "success": success, "truncated": truncated, "action_shape": list(env.action_space.shape),
            "state_l2_delta": check_motion(env, initial_state), "rgbd": [first, final]}


def run_trial(args, output):
    """用原版 Panda 和 PickCube 运行短基线，退出前关闭仿真场景。"""
    mode = "rgbd" if args.rgbd else "state"
    with software_backend() if args.rgbd else nullcontext("none") as backend:
        env = gym.make("PickCube-v1", obs_mode=mode, sim_backend="cpu", render_backend=backend)
        try:
            return {"mode": mode, "render_backend": backend, **collect_metrics(env, args, output)}
        finally:
            env.close()


def main():
    """执行有限步进，并保留可供课程验收的 JSON 指标。"""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--steps", type=int, choices=range(1, 51), default=8, metavar="1–50")
    parser.add_argument("--seed", type=int, default=17)
    parser.add_argument("--rgbd", action="store_true")
    args = parser.parse_args()
    output = Path(os.environ["EW_RUN_DIR"])
    metrics = json.dumps(run_trial(args, output), indent=2)
    (output / "metrics.json").write_text(metrics + "\n", encoding="utf-8")
    print(metrics)


if __name__ == "__main__":
    main()
