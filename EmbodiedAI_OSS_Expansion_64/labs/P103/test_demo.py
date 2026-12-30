from dataclasses import replace
import unittest

from demo import NANOSECONDS, PoseSample, check_freshness, clock_step_ns, compare_odometry_and_tf


class GazeboMessageContractTest(unittest.TestCase):
    sample = PoseSample(NANOSECONDS, "vehicle/odom", "vehicle/base", (0.5, 0.0, 0.0), (0.0, 0.0, 0.0, 1.0))

    def test_equivalent_quaternion_sign(self):
        transform = replace(self.sample, quaternion_xyzw=(0.0, 0.0, 0.0, -1.0))
        compare_odometry_and_tf(self.sample, transform)

    def test_reject_wrong_frame(self):
        transform = replace(self.sample, child="another_vehicle/base")
        with self.assertRaisesRegex(ValueError, "坐标系"):
            compare_odometry_and_tf(self.sample, transform)

    def test_reject_mismatched_stamp(self):
        transform = replace(self.sample, stamp_ns=NANOSECONDS + 1)
        with self.assertRaisesRegex(ValueError, "时间戳"):
            compare_odometry_and_tf(self.sample, transform)

    def test_reject_different_positions(self):
        transform = replace(self.sample, position_m=(0.75, 0.0, 0.0))
        with self.assertRaisesRegex(ValueError, "平移"):
            compare_odometry_and_tf(self.sample, transform)

    def test_positive_clock_delta(self):
        self.assertEqual(clock_step_ns(0, 1_000_000), 1_000_000)

    def test_reject_clock_rewind(self):
        with self.assertRaisesRegex(ValueError, "倒退"):
            clock_step_ns(NANOSECONDS, 0)

    def test_reject_stale_pose(self):
        with self.assertRaisesRegex(ValueError, "过期"):
            check_freshness(2 * NANOSECONDS, NANOSECONDS, NANOSECONDS // 2)


if __name__ == "__main__":
    unittest.main()
