"""检验 L0 基线的释放条件、单位和输入边界。"""

import unittest

from drop_reference import CUBE_EDGE, GRAVITY, INITIAL_HEIGHT, contact_time, free_fall


class FreeFallReferenceTests(unittest.TestCase):
    def test_initial_pose(self):
        self.assertEqual(free_fall(0), (INITIAL_HEIGHT, 0.0))

    def test_precontact_velocity_and_height(self):
        height, velocity = free_fall(0.1)
        self.assertAlmostEqual(height, 1.45095)
        self.assertAlmostEqual(velocity, -0.981)

    def test_contact_with_plane(self):
        self.assertAlmostEqual(free_fall(contact_time())[0], CUBE_EDGE / 2)
        self.assertLess(free_fall(contact_time())[1], -GRAVITY / 2)

    def test_out_of_bounds_time(self):
        for invalid in (-0.01, contact_time() + 0.01, float("nan"), float("inf")):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                free_fall(invalid)


if __name__ == "__main__":
    unittest.main()
