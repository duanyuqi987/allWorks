#!/usr/bin/env python3
"""实测上游 PPO 对固定输入的 CPU 续跑、学习更新与种子复现。"""

import json
import os
from pathlib import Path
from runpy import run_path

import torch


def actor_params(runner):
    """返回用于比较训练前后差异的一份同形 CPU 参数向量。"""
    return torch.cat([p.detach().cpu().flatten() for p in runner.alg.actor.parameters()])


def learn(fixture, seed):
    """构建上游向量测试夹具并完成两轮 PPO 学习。"""
    torch.manual_seed(seed)
    runner = fixture["_build_runner"](model_type="mlp")
    before = actor_params(runner)
    runner.learn(num_learning_iterations=2)
    after = actor_params(runner)
    policy = runner.get_inference_policy()
    with torch.inference_mode():
        actions = policy(runner.env.get_observations())
    assert actions.device.type == "cpu" and tuple(actions.shape) == (4, 4)
    assert runner.current_learning_iteration == 1 and torch.isfinite(actions).all()
    assert not torch.equal(before, after)
    return before, after, actions


def main():
    """同一随机种子应产生一致的参数和动作，其他种子应改变参数。"""
    torch.set_num_threads(1)
    torch.use_deterministic_algorithms(True)
    repo = Path(os.environ["EW_REPO"])
    fixture = run_path(str(repo / "tests/runners/test_on_policy_runner.py"))
    before, first, actions = learn(fixture, seed=7)
    _, repeated, repeated_actions = learn(fixture, seed=7)
    _, changed, _ = learn(fixture, seed=41)
    assert torch.equal(first, repeated) and torch.equal(actions, repeated_actions)
    assert not torch.equal(first, changed)
    result = {"envs": 4, "steps_per_env": 8, "iterations": 2, "policy_parameters": first.numel(),
              "parameter_delta_l2": (first - before).norm().item(),
              "repeat_max_abs_error": (first - repeated).abs().max().item(),
              "actions_shape": list(actions.shape)}
    rendered = json.dumps(result, ensure_ascii=False)
    (Path(os.environ["EW_RUN_DIR"]) / "metrics.json").write_text(rendered + "\n")
    print(rendered)


if __name__ == "__main__":
    main()
