"""从上游任务注册表构建真实 CPU 环境并短程推进。"""

import json
import os
from pathlib import Path
import random
import unittest

from mujoco_playground._src.rl import env_registry
import numpy as np
import torch
from torch.utils import _pytree


def rollout(seed, name):
    """执行一次 reset 和八次 CPU step，返回 MDP 张量与输出规格。"""
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)
    registry_entry = env_registry.get(name)
    env = registry_entry.env_builder(nworld=1, device="cpu")
    initial = env.reset()
    actions = {key: torch.from_numpy(np.zeros(spec.shape, dtype=spec.dtype))
               for key, spec in env.action_spec().items()}
    initial_shapes = [list(t.shape) for t in _pytree.tree_leaves(initial.observation)
                      if isinstance(t, torch.Tensor)]
    states = [torch.as_tensor(initial.step_type).flatten().tolist()]
    rewards = []
    for _ in range(8):
        result = env.step(actions)
        leaves, _ = _pytree.tree_flatten_with_path(result.reward)
        rewards.append({_pytree.keystr(path): torch.as_tensor(value).flatten().tolist()
                        for path, value in leaves})
        states.append(torch.as_tensor(result.step_type).flatten().tolist())
    end_observation = [t.detach().clone() for t in _pytree.tree_leaves(result.observation)
                       if isinstance(t, torch.Tensor)]
    settings = registry_entry.env_cfg_fn()
    sim = settings.sim
    metrics = {"device": env.xpu_device, "steps": len(rewards), "seed": seed,
               "action_shapes": {k: list(v.shape) for k, v in actions.items()},
               "observation_shapes": initial_shapes, "rewards": rewards, "step_types": states,
               "sim_dt": sim.simulation_timestep, "ctrl_dt": sim.control_timestep}
    return metrics, end_observation


class CpuRolloutTests(unittest.TestCase):
    """检查官方任务短闭环、可复现种子与无效任务 ID。"""

    def test_pick_cube(self):
        """核对官方抓取环境在 CPU 的有限观测、动作及步数。"""
        metrics, observation = rollout(7, "SO101PickCube")
        self.assertEqual(metrics["device"], "cpu")
        self.assertEqual(metrics["steps"], 8)
        self.assertTrue(metrics["action_shapes"])
        self.assertTrue(observation)
        self.assertTrue(all(torch.isfinite(t).all().item() for t in observation))
        for values in metrics["rewards"]:
            self.assertTrue(values)
            self.assertTrue(all(np.isfinite(series).all() for series in values.values()))
        self.assertTrue(all(value in (0, 1, 2) for row in metrics["step_types"] for value in row))
        repeated, repeated_observation = rollout(7, "SO101PickCube")
        self.assertEqual(metrics, repeated)
        self.assertEqual(len(observation), len(repeated_observation))
        for actual, expected in zip(observation, repeated_observation):
            torch.testing.assert_close(actual, expected)
        run = Path(os.environ["EW_RUN_DIR"])
        (run / "metrics.json").write_text(json.dumps(metrics, indent=2) + "\n")
        print(json.dumps(metrics))

    def test_invalid_task(self):
        """不存在的任务名必须在创建仿真环境之前报错。"""
        with self.assertRaisesRegex(ValueError, "not found"):
            env_registry.get("AllWorksMissingTask")


if __name__ == "__main__":
    torch.set_num_threads(4)
    unittest.main(verbosity=2)
