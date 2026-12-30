"""检查平衡点、重力方向、时间离散误差和异常步长。"""

import math
import unittest

from demo import Pendulum, max_energy_error, simulate


class PendulumTest(unittest.TestCase):
    def test_rest_equilibrium(self):
        """最低点静止时应保持零角度和零角速度。"""
        self.assertEqual(simulate(Pendulum(), (0.0, 0.0), 0.01, 10)[-1], (0.0, 0.0))

    def test_initial_acceleration(self):
        """释放正角度时，重力应使单摆加速回到低点。"""
        model = Pendulum()
        self.assertAlmostEqual(model.acceleration(0.3, 0.0, 0.0), -9.81 / 0.5 * math.sin(0.3))

    def test_energy_error_reduces_at_smaller_step(self):
        """相同时间区间内用更小步长降低守恒能量误差。"""
        model = Pendulum()
        initial = (0.3, 0.0)
        coarse = max_energy_error(model, simulate(model, initial, 0.02, 100))
        fine = max_energy_error(model, simulate(model, initial, 0.005, 400))
        self.assertLess(fine, coarse / 2.0)

    def test_invalid_time_step(self):
        """拒绝零步长和非有限步长。"""
        for dt in (0.0, float("nan")):
            with self.subTest(dt=dt), self.assertRaises(ValueError):
                simulate(Pendulum(), (0.3, 0.0), dt, 10)


if __name__ == "__main__":
    unittest.main()
