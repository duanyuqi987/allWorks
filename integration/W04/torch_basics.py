"""在 CPU 跑固定种子的训练、留出验证、重载和最小强化学习接口。"""

import json
import os
from pathlib import Path
import unittest

import torch


def fit(x, y):
    """用独立训练集拟合线性模型并返回逐步误差。"""
    generator = torch.Generator().manual_seed(42)
    model = torch.nn.Linear(1, 1)
    with torch.no_grad():
        model.weight.copy_(torch.rand((1, 1), generator=generator))
        model.bias.zero_()
    optimizer = torch.optim.SGD(model.parameters(), lr=0.1)
    history = []
    for _ in range(120):
        mse = (model(x) - y).square().mean()
        optimizer.zero_grad()
        mse.backward()
        optimizer.step()
        history.append(float(mse.detach()))
    return model, history


def step(position, action, elapsed, horizon=5):
    """移动离散状态并分别返回终止、截断两个标记。"""
    if action not in (-1, 1):
        raise ValueError("action must be -1 or 1")
    updated = position + action
    terminated = updated >= 3
    truncated = elapsed + 1 >= horizon and not terminated
    return updated, float(terminated), terminated, truncated


class TrainingTests(unittest.TestCase):
    """验证无数据交集、训练指标、序列化与控制流。"""

    def test_fit_and_reload(self):
        """留出集验收并逐元素验证 checkpoint 恢复结果。"""
        train = torch.tensor([[-1.0], [-0.4], [0.2], [0.9]])
        holdout = torch.tensor([[-0.7], [0.4], [1.2]])
        self.assertTrue(set(train[:, 0].tolist()).isdisjoint(holdout[:, 0].tolist()))
        model, history = fit(train, 2 * train + 0.25)
        with torch.inference_mode():
            prediction = model(holdout)
            holdout_mse = float((prediction - (2 * holdout + 0.25)).square().mean())
        self.assertGreater(history[0], history[-1])
        self.assertLess(holdout_mse, 1e-6)
        run = Path(os.environ["EW_RUN_DIR"])
        checkpoint = run / "linear.pt"
        torch.save(model.state_dict(), checkpoint)
        recovered = torch.nn.Linear(1, 1)
        recovered.load_state_dict(torch.load(checkpoint, map_location="cpu", weights_only=True))
        torch.testing.assert_close(recovered(holdout), prediction, rtol=0, atol=0)
        details = {"seed": 42, "device": "cpu", "torch": torch.__version__,
                   "cuda_available": torch.cuda.is_available(), "validation_mse": holdout_mse,
                   "training_mse": history}
        (run / "metrics.json").write_text(json.dumps(details, indent=2) + "\n")
        print(f"initial={history[0]:.8g}, last={history[-1]:.8g}, holdout={holdout_mse:.8g}")

    def test_episode_boundaries(self):
        """覆盖自然终止、时间截断、非法动作。"""
        self.assertEqual(step(2, 1, 4), (3, 1.0, True, False))
        self.assertEqual(step(0, -1, 4), (-1, 0.0, False, True))
        with self.assertRaisesRegex(ValueError, "action must be"):
            step(0, 0, 0)


if __name__ == "__main__":
    torch.set_num_threads(1)
    unittest.main(verbosity=2)
