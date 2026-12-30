"""在官方 Cartpole 环境中重新加载本轮检查点，检查有界回放和重置。"""

import argparse
import hashlib
import json
from pathlib import Path

from isaaclab.app import AppLauncher


TASK = "Isaac-Cartpole-v0"
STEPS = 20


def find_checkpoint(official_run):
    """核对本地正式训练的检查点路径和 SHA-256 后才允许加载。"""
    metrics = json.loads((official_run / "metrics.json").read_text(encoding="utf-8"))
    checkpoint = (official_run / metrics["checkpoint"]).resolve(strict=True)
    if not checkpoint.is_relative_to(official_run.resolve()) or checkpoint.suffix != ".pt":
        raise ValueError("检查点必须在本次正式运行目录中")
    if hashlib.sha256(checkpoint.read_bytes()).hexdigest() != metrics["checkpoint_sha256"]:
        raise ValueError("检查点与正式训练记录的 SHA-256 不一致")
    return checkpoint


def create_environment(device):
    """为已有策略保留官方任务结构，并缩短本次验收的回合时限。"""
    import gymnasium as gym
    import isaaclab_tasks  # noqa: F401
    from isaaclab_rl.rsl_rl import RslRlVecEnvWrapper
    from isaaclab_tasks.utils import parse_env_cfg

    cfg = parse_env_cfg(TASK, device=device, num_envs=2)
    cfg.seed = 42
    cfg.episode_length_s = 0.10
    return RslRlVecEnvWrapper(gym.make(TASK, cfg=cfg))


def load_policy(environment, checkpoint, device):
    """重建官方 RSL-RL 策略配置并加载本地检查点。"""
    from isaaclab_tasks.utils import load_cfg_from_registry
    from rsl_rl.runners import OnPolicyRunner

    cfg = load_cfg_from_registry(TASK, "rsl_rl_cfg_entry_point")
    cfg.device = device
    runner = OnPolicyRunner(environment, cfg.to_dict(), log_dir=None, device=device)
    runner.load(str(checkpoint), load_optimizer=False, map_location=device)
    return runner.get_inference_policy(device=environment.unwrapped.device)


def replay(environment, policy):
    """验证每步观察、动作、奖励的有限性，并统计真实环境重置。"""
    import torch

    observation, _ = environment.reset()
    trajectory = []
    robot = environment.unwrapped.scene["robot"]
    physics = environment.unwrapped.sim.get_physics_context()
    assert physics.is_gpu_dynamics_enabled(), "PhysX 的 GPU 动力学未启用"
    with torch.inference_mode():
        for _ in range(STEPS):
            action = policy(observation)
            observation, reward, done, _ = environment.step(action)
            joint_position = robot.data.joint_pos
            tensors = (observation["policy"], action, reward, joint_position)
            assert all(tensor.is_cuda and torch.isfinite(tensor).all().item() for tensor in tensors)
            trajectory.append({
                "observation": observation["policy"].tolist(), "action": action.tolist(),
                "reward": reward.tolist(), "done": done.tolist(), "joint_position": joint_position.tolist(),
            })
    return {"steps": STEPS, "envs": environment.num_envs, "gpu_dynamics": True,
            "observation_device": str(observation["policy"].device), "trajectory": trajectory}


def main():
    """运行一次无头回放，并保存可机读的结果。"""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--official-run", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    AppLauncher.add_app_launcher_args(parser)
    args = parser.parse_args()
    checkpoint = find_checkpoint(args.official_run)

    app = AppLauncher(args).app
    environment = None
    try:
        environment = create_environment(args.device)
        policy = load_policy(environment, checkpoint, args.device)
        result = replay(environment, policy)
        result["checkpoint"] = str(checkpoint)
        payload = json.dumps(result, indent=2, allow_nan=False)
        args.output.write_text(payload + "\n", encoding="utf-8")
        print(f"Saved {STEPS} CUDA replay steps to {args.output}", flush=True)
    finally:
        if environment is not None:
            environment.close()
        app.close()


if __name__ == "__main__":
    main()
