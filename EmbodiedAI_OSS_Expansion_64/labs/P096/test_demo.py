import math
import unittest

from demo import fall_state, pendulum_energy, step_count


class ReferenceTest(unittest.TestCase):
    def test_fall_matches_closed_form(self):
        height, speed = fall_state(0.2)
        self.assertAlmostEqual(height, 0.8038)
        self.assertAlmostEqual(speed, -1.962)

    def test_pendulum_energy_at_two_simple_states(self):
        self.assertAlmostEqual(pendulum_energy(0.0, 2.0), 2.002)
        self.assertAlmostEqual(pendulum_energy(math.pi / 2, 0.0), 9.81)

    def test_step_schedule_is_exact(self):
        self.assertEqual(step_count(1.0, 0.002), 500)

    def test_invalid_schedule_is_rejected(self):
        for interval in (0.0, -0.01, math.nan, 0.3):
            with self.subTest(interval=interval), self.assertRaises(ValueError):
                step_count(1.0, interval)


if __name__ == "__main__":
    unittest.main()
