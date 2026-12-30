import unittest

import numpy as np

from control_trial import create_environment, measure_replay, step_checked


class ControlSuiteContractTest(unittest.TestCase):
    def test_fixed_seed_replay_has_real_dynamics_and_bounded_reward(self):
        metrics, traces = measure_replay()
        self.assertTrue(metrics["same_seed_trace_equal"])
        self.assertEqual(traces["reference"], traces["repeated"])
        self.assertNotEqual(traces["reference"][0]["qpos"], traces["other_seed"][0]["qpos"])
        self.assertNotEqual(traces["reference"][-1]["qpos"], traces["zero_action"][-1]["qpos"])
        self.assertGreater(metrics["reward_sum"], 0)
        self.assertAlmostEqual(metrics["last_time_s"], 0.20)

    def test_action_validation_prevents_invalid_physics_steps(self):
        environment = create_environment(42)
        environment.reset()
        position = environment.physics.data.qpos.copy()
        for invalid in ([], [0.0, 0.5], [1.1], [float("nan")]):
            with self.subTest(action=invalid), self.assertRaises(ValueError):
                step_checked(environment, invalid)
            np.testing.assert_array_equal(environment.physics.data.qpos, position)
            self.assertEqual(environment.physics.data.time, 0.0)
        self.assertTrue(step_checked(environment, [0.0]).mid())


if __name__ == "__main__":
    unittest.main()
