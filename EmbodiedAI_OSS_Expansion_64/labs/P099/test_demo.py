import unittest

from demo import GRAVITY, example, fall


class FallingSphereTest(unittest.TestCase):
    def test_free_fall_discrete_update(self):
        samples = fall(10.0, 0.05, 0.01, 4, 0.5)
        self.assertAlmostEqual(samples[-1].velocity_m_s, -GRAVITY * 0.04)
        self.assertAlmostEqual(samples[-1].height_m, 10.0 - GRAVITY * 0.01**2 * 10)
        self.assertFalse(any(sample.hit_ground for sample in samples))

    def test_contact_time_within_one_sample(self):
        self.assertLess(example()["contact_time_error_s"], 0.005)

    def test_resting_contact_for_zero_restitution(self):
        samples = fall(0.2, 0.05, 0.01, 35, 0.0)
        self.assertEqual(samples[-1].height_m, 0.05)
        self.assertEqual(samples[-1].velocity_m_s, 0.0)
        self.assertTrue(samples[-1].hit_ground)

    def test_restitution_scales_incoming_velocity(self):
        samples = fall(0.5, 0.05, 0.005, 100, 0.5)
        index = next(i for i, sample in enumerate(samples) if sample.hit_ground)
        incoming = samples[index - 1].velocity_m_s - GRAVITY * 0.005
        self.assertAlmostEqual(samples[index].velocity_m_s, -0.5 * incoming)
        self.assertTrue(all(sample.height_m >= 0.05 for sample in samples))

    def test_reject_invalid_step_and_penetrating_start(self):
        with self.assertRaises(ValueError):
            fall(0.5, 0.05, 0, 100, 0.5)
        with self.assertRaises(ValueError):
            fall(0.03, 0.05, 0.005, 100, 0.5)

    def test_reject_nonfinite_or_invalid_restitution(self):
        with self.assertRaises(ValueError):
            fall(float("nan"), 0.05, 0.005, 100, 0.5)
        with self.assertRaises(ValueError):
            fall(0.5, 0.05, 0.005, 100, 1.1)


if __name__ == "__main__":
    unittest.main()
