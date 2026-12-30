"""验证 H2O 上游 CPU 策略接口和 GAE 回报截止语义。"""

import json
import unittest

import torch
from rsl_rl.modules.actor_critic import ActorCritic
from rsl_rl.storage.rollout_storage import RolloutStorage


class PolicyTests(unittest.TestCase):
    """覆盖 actor/critic 分离的观察契约和终止回报。"""

    def test_actor_critic_dimensions(self):
        """两种观察使用原接口的独立输入层，错误长度立即失败。"""
        torch.manual_seed(42)
        network = ActorCritic(90, 167, 19, actor_hidden_dims=[32], critic_hidden_dims=[32])
        observations = torch.zeros(2, 90)
        privileged = torch.zeros(2, 167)
        with torch.inference_mode():
            action = network.act_inference(observations)
            values = network.evaluate(privileged)
            self.assertEqual(tuple(action.shape), (2, 19))
            self.assertEqual(tuple(values.shape), (2, 1))
            self.assertTrue(torch.isfinite(action).all())
            with self.assertRaisesRegex(RuntimeError, "shapes cannot be multiplied"):
                network.act_inference(torch.zeros(2, 89))

    def test_gae_stops_at_terminal(self):
        """回合结束时不会把下一状态价值传回已经结束的序列。"""
        storage = RolloutStorage(2, 2, [90], [167], [19], device="cpu")
        storage.rewards[..., 0] = torch.tensor([[3.0, 4.0], [1.0, 2.0]])
        storage.dones[..., 0] = torch.tensor([[0, 1], [1, 0]], dtype=torch.uint8)
        storage.compute_returns(last_values=torch.full((2, 1), 10.0), gamma=0.5, lam=1.0)
        torch.testing.assert_close(storage.returns[..., 0], torch.tensor([[3.5, 4.0], [1.0, 7.0]]))
        print(json.dumps({"returns": storage.returns[..., 0].tolist()}))


if __name__ == "__main__":
    unittest.main(verbosity=2)
