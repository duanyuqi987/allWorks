"""检查自由落体、首次接触、反弹和异常参数。"""

import math
import unittest

from demo import GRAVITY_MPS2, VerticalState, simulate_drop, step


class DropTest(unittest.TestCase):
    def test_first_contact_and_rest(self):
        """首次接触时间接近解析解，末状态停在球半径高度。"""
        dt = 1.0 / 240.0
        result = simulate_drop(dt, steps=480)
        ideal_contact_s = math.sqrt(2.0 * (1.0 - 0.05) / GRAVITY_MPS2)
        self.assertAlmostEqual(result["first_contact_s"], ideal_contact_s, delta=dt)
        self.assertAlmostEqual(result["end_height_m"], 0.05)
        self.assertAlmostEqual(result["end_speed_mps"], 0.0)

    def test_restitution_at_impact(self):
        """确认法向速度换向且恢复系数控制反弹速度。"""
        state = step(VerticalState(height_m=0.06, speed_mps=-1.0), 0.02, 0.05, 0.5)
        self.assertTrue(state.in_contact)
        self.assertAlmostEqual(state.height_m, 0.05)
        self.assertAlmostEqual(state.speed_mps, 0.5 * (1.0 + GRAVITY_MPS2 * 0.02))

    def test_invalid_inputs(self):
        """拒绝零步长、初始穿透及超过 1 的恢复系数。"""
        for dt, radius, restitution in ((0.0, 0.05, 0.0), (0.01, 2.0, 0.0), (0.01, 0.05, 1.1)):
            with self.subTest(dt=dt, radius=radius, restitution=restitution), self.assertRaises(ValueError):
                step(VerticalState(1.0), dt, radius, restitution)


if __name__ == "__main__":
    unittest.main()
