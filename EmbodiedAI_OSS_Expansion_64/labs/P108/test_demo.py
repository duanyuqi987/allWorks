import unittest

from demo import check_action, check_episode


class ManipulationEpisodeTest(unittest.TestCase):
    def test_accept_in_range_action(self):
        self.assertEqual(check_action([0.0, 1.0], [-1.0, -1.0], [1.0, 1.0]), (0.0, 1.0))

    def test_reject_wrong_action_dimension(self):
        with self.assertRaisesRegex(ValueError, "维数"):
            check_action([0.0], [-1.0, -1.0], [1.0, 1.0])

    def test_reject_out_of_range_action(self):
        with self.assertRaisesRegex(ValueError, "超出"):
            check_action([1.1], [-1.0], [1.0])

    def test_reject_nonfinite_action(self):
        with self.assertRaisesRegex(ValueError, "非有限"):
            check_action([float("nan")], [-1.0], [1.0])

    def test_reject_steps_after_done(self):
        samples = [{"time_s": 0.05, "reward": 0.0, "done": True},
                   {"time_s": 0.10, "reward": 0.0, "done": False}]
        with self.assertRaisesRegex(ValueError, "终止后"):
            check_episode(samples)

    def test_accept_increasing_clock(self):
        samples = [{"time_s": 0.05, "reward": 0.0, "done": False},
                   {"time_s": 0.10, "reward": 0.0, "done": True}]
        self.assertEqual(check_episode(samples), 2)


if __name__ == "__main__":
    unittest.main()
