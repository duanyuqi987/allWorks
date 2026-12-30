import unittest

from engine_trial import (
    compare_model_formats,
    drop_metrics,
    pendulum_metrics,
    require_floor_contact,
    simulate_drop,
    simulate_pendulum,
)


class PhysicsContractTest(unittest.TestCase):
    def test_ball_matches_fall_reference_and_settles_on_floor(self):
        coarse = drop_metrics(*simulate_drop(0.002))
        fine = drop_metrics(*simulate_drop(0.001))
        require_floor_contact(coarse)
        require_floor_contact(fine)
        self.assertLess(coarse["precontact_height_rmse_m"], 0.003)
        self.assertLess(fine["precontact_height_rmse_m"], coarse["precontact_height_rmse_m"])
        self.assertLess(fine["sensor_max_error_m"], 1e-12)

    def test_contact_guard_fails_when_collisions_are_disabled(self):
        disabled = drop_metrics(*simulate_drop(0.002, contact=False))
        self.assertLess(disabled["last_height_m"], 0.0)
        self.assertEqual(disabled["contact_steps"], 0)
        with self.assertRaisesRegex(AssertionError, "正法向接触力"):
            require_floor_contact(disabled)

    def test_rk4_lowers_pendulum_energy_error(self):
        euler = pendulum_metrics(*simulate_pendulum("pendulum.xml", "EULER", 0.01))
        rk4 = pendulum_metrics(*simulate_pendulum("pendulum.xml", "RK4", 0.01))
        self.assertLess(rk4["max_relative_energy_error"], 1e-5)
        self.assertLess(rk4["max_relative_energy_error"], euler["max_relative_energy_error"])
        self.assertLess(rk4["max_energy_reference_error_j"], 1e-10)

    def test_mjcf_and_urdf_hinge_evolve_equivalently(self):
        difference = compare_model_formats()
        self.assertLess(difference["angle_max_delta_rad"], 1e-9)
        self.assertLess(difference["velocity_max_delta_rad_s"], 1e-9)


if __name__ == "__main__":
    unittest.main()
