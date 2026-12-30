import unittest

from demo import ToyBalance


class EpisodeProtocolTest(unittest.TestCase):
    def test_reset_step_and_time_limit(self):
        env = ToyBalance(seed=42, max_steps=2)
        first = env.reset()
        self.assertEqual(first.step_type, "FIRST")
        self.assertIsNone(first.reward)
        self.assertIsNone(first.discount)
        mid = env.step(0.3)
        self.assertEqual(mid.step_type, "MID")
        self.assertNotEqual(mid.observation, first.observation)
        last = env.step(-0.3)
        self.assertEqual(last.step_type, "LAST")
        self.assertEqual(last.discount, 1.0)
        self.assertEqual(env.step(0.0).step_type, "FIRST")

    def test_same_seed_replays_same_states(self):
        first = ToyBalance(seed=42, max_steps=3)
        second = ToyBalance(seed=42, max_steps=3)
        self.assertEqual(first.reset(), second.reset())
        for action in (0.3, 0.1, -0.2):
            self.assertEqual(first.step(action), second.step(action))
        self.assertNotEqual(ToyBalance(seed=43).reset(), ToyBalance(seed=42).reset())

    def test_invalid_action_does_not_consume_a_step(self):
        env = ToyBalance(seed=42, max_steps=1)
        env.reset()
        for action in ([0.0, 0.5], 1.1, float("nan")):
            with self.subTest(action=action), self.assertRaises(ValueError):
                env.step(action)
        self.assertEqual(env.step(0.0).step_type, "LAST")


if __name__ == "__main__":
    unittest.main()
