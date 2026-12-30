from math import pi
from random import Random
import unittest

from demo import Pose2D, WheelGeometry, integrate_wheel_step, perturb_wheel_step, run_offline


class DifferentialOdometryTest(unittest.TestCase):
    geometry = WheelGeometry(0.032, 0.136)

    def test_equal_wheel_increments_move_forward(self):
        pose = integrate_wheel_step(Pose2D(), self.geometry, 1.0, 1.0)
        self.assertAlmostEqual(pose.x_m, self.geometry.radius_m)
        self.assertEqual((pose.y_m, pose.heading_rad), (0.0, 0.0))

    def test_constant_curvature_quarter_circle(self):
        radius = 0.4
        left, right = (pi * (radius + sign * self.geometry.separation_m / 2) / (2 * self.geometry.radius_m)
                       for sign in (-1, 1))
        pose = integrate_wheel_step(Pose2D(), self.geometry, left, right)
        self.assertAlmostEqual(pose.x_m, radius)
        self.assertAlmostEqual(pose.y_m, radius)
        self.assertAlmostEqual(pose.heading_rad, pi / 2)

    def test_reject_invalid_geometry(self):
        with self.assertRaisesRegex(ValueError, "轮距"):
            WheelGeometry(0.032, 0.0)

    def test_reject_invalid_measurement(self):
        with self.assertRaisesRegex(ValueError, "轮角"):
            integrate_wheel_step(Pose2D(), self.geometry, float("nan"), 1.0)

    def test_reject_negative_standard_deviation(self):
        with self.assertRaisesRegex(ValueError, "标准差"):
            perturb_wheel_step(0.1, 0.1, Random(102), -0.1)

    def test_noise_is_reproducible_and_changes_estimate(self):
        result = run_offline()
        self.assertEqual(result, run_offline())
        self.assertNotEqual(result["clean"], result["noisy"])


if __name__ == "__main__":
    unittest.main()
