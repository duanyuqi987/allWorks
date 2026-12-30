"""对锁定 PHC 的可独立 CPU 执行的终止和奖励函数做对照。"""

import ast
import os
import unittest
from pathlib import Path

import torch


def load_functions():
    """加载原函数的运算体，避开上游运行时的全局导入。"""
    path = Path(os.environ["EW_ROOT"]) / "upstream/W17/P026/phc/env/tasks/humanoid_im.py"
    source = ast.parse(path.read_text())
    selected = {"compute_humanoid_im_reset", "compute_point_goal_reward"}
    functions = []
    for node in source.body:
        if isinstance(node, ast.FunctionDef) and node.name in selected:
            node.decorator_list = []
            functions.append(node)
    assert len(functions) == len(selected)
    namespace = {"torch": torch}
    exec(compile(ast.Module(body=functions, type_ignores=[]), str(path), "exec"), namespace)
    return namespace


class ResetTests(unittest.TestCase):
    """验证模拟中的跟踪误差终止、初始帧保护及时间结束。"""

    @classmethod
    def setUpClass(cls):
        """读取无 Isaac Gym 依赖的原函数。"""
        cls.actual = load_functions()

    def test_early_termination_and_time_limit(self):
        """只有超过误差阈值且已超过首帧的环境记作失败。"""
        position = torch.zeros((4, 2, 3))
        position[0, 0, 0] = 0.6
        position[2, 0, 0] = 0.6
        reset, terminated = self.actual["compute_humanoid_im_reset"](
            torch.zeros(4, dtype=torch.long), torch.tensor([2, 4, 1, 2]),
            torch.zeros_like(position), torch.tensor([1]), position,
            torch.zeros_like(position), torch.tensor([False, True, False, False]),
            True, torch.tensor([0.4, 0.4]), False, False,
        )
        torch.testing.assert_close(reset, torch.tensor([1, 1, 0, 0]))
        torch.testing.assert_close(terminated, torch.tensor([1, 0, 0, 0]))

    def test_goal_improvement_clip(self):
        """前进奖励上限 3，后退保留负值。"""
        reward, _ = self.actual["compute_point_goal_reward"](
            torch.tensor([2.0, 1.0, 1.0]), torch.tensor([1.0, 0.9, 1.5]),
        )
        torch.testing.assert_close(reward, torch.tensor([3.0, 0.9, -4.5]))


if __name__ == "__main__":
    unittest.main(verbosity=2)
