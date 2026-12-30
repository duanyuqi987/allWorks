"""在隔离 CPU 环境验证固定 checkout 的 LeggedRobot 奖励函数。"""

import ast
import json
import os
import unittest
from pathlib import Path
from types import SimpleNamespace

import torch


def load_rewards():
    """编译原源码里不依赖 Isaac Gym 的四个奖励方法。"""
    source = Path(os.environ["EW_ROOT"]) / (
        "upstream/W14/P020/legged_gym/envs/base/legged_robot.py"
    )
    tree = ast.parse(source.read_text())
    robot = next(node for node in tree.body if getattr(node, "name", "") == "LeggedRobot")
    names = {
        "_reward_tracking_lin_vel", "_reward_torques",
        "_reward_action_rate", "_reward_termination",
    }
    methods = [node for node in robot.body if getattr(node, "name", "") in names]
    assert len(methods) == len(names)
    return ast.Module(body=methods, type_ignores=[]), source


class RewardTests(unittest.TestCase):
    """覆盖正常速度跟踪、动作变化及截断的奖励语义。"""

    @classmethod
    def setUpClass(cls):
        """加载原函数并保留精确的源码路径和行号。"""
        methods, path = load_rewards()
        cls.rewards = {"torch": torch}
        exec(compile(methods, str(path), "exec"), cls.rewards)

    def test_following_and_deviation(self):
        """平面速度完全命中时是 1，误差 1 m/s 时为 exp(-4)。"""
        state = SimpleNamespace(
            commands=torch.tensor([[0.5, 0.0, 0.0], [0.5, 0.0, 0.0]]),
            base_lin_vel=torch.tensor([[0.5, 0.0, 0.0], [-0.5, 0.0, 0.0]]),
            cfg=SimpleNamespace(rewards=SimpleNamespace(tracking_sigma=0.25)),
        )
        actual = self.rewards["_reward_tracking_lin_vel"](state)
        torch.testing.assert_close(actual, torch.exp(torch.tensor([0.0, -4.0])))
        print(json.dumps({"tracking_reward": actual.tolist()}))

    def test_torques_and_action_change(self):
        """分项罚量采用各关节平方和，动作仅按相邻样本差分。"""
        state = SimpleNamespace(
            torques=torch.tensor([[0.0, -3.0]]), actions=torch.tensor([[0.0, 1.0]]),
            last_actions=torch.tensor([[0.0, -1.0]]),
        )
        torch.testing.assert_close(self.rewards["_reward_torques"](state), torch.tensor([9.0]))
        torch.testing.assert_close(self.rewards["_reward_action_rate"](state), torch.tensor([4.0]))

    def test_time_limit_is_not_failure(self):
        """只对非超时终止的环境返回终止惩罚标记。"""
        state = SimpleNamespace(
            reset_buf=torch.tensor([True, True, False]),
            time_out_buf=torch.tensor([True, False, False]),
        )
        result = self.rewards["_reward_termination"](state)
        torch.testing.assert_close(result, torch.tensor([False, True, False]))


if __name__ == "__main__":
    unittest.main(verbosity=2)
