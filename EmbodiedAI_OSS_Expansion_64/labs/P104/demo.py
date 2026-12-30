"""用标准库计算单摆状态和能量，角度从竖直向下计。"""

import json
import math
from dataclasses import dataclass


@dataclass(frozen=True)
class Pendulum:
    """质点单摆参数，使用千克、米、秒和弧度。"""

    mass_kg: float = 1.0
    length_m: float = 0.5
    gravity_mps2: float = 9.81
    damping_nm_per_radps: float = 0.0

    def acceleration(self, angle_rad: float, speed_radps: float, torque_nm: float) -> float:
        """根据外力矩、重力矩及黏滞阻尼计算角加速度。"""
        gravity_torque = self.mass_kg * self.gravity_mps2 * self.length_m * math.sin(angle_rad)
        damping_torque = self.damping_nm_per_radps * speed_radps
        inertia = self.mass_kg * self.length_m**2
        return (torque_nm - gravity_torque - damping_torque) / inertia

    def energy(self, angle_rad: float, speed_radps: float) -> float:
        """计算动能与相对于最低点的势能，单位为焦耳。"""
        kinetic = 0.5 * self.mass_kg * (self.length_m * speed_radps)**2
        potential = self.mass_kg * self.gravity_mps2 * self.length_m * (1.0 - math.cos(angle_rad))
        return kinetic + potential


def simulate(model: Pendulum, initial: tuple[float, float], dt: float, steps: int) -> list[tuple[float, float]]:
    """用半隐式欧拉计算无外力矩轨迹，序列包含初始角度和角速度。"""
    if not math.isfinite(dt) or dt <= 0 or steps < 1:
        raise ValueError("步长必须为有限正数，步数必须大于零")
    angle, speed = initial
    states = [(angle, speed)]
    for _ in range(steps):
        speed += dt * model.acceleration(angle, speed, torque_nm=0.0)
        angle += dt * speed
        states.append((angle, speed))
    return states


def max_energy_error(model: Pendulum, states: list[tuple[float, float]]) -> float:
    """计算一条轨迹相对于初始机械能的最大绝对偏差。"""
    initial_energy = model.energy(*states[0])
    return max(abs(model.energy(*state) - initial_energy) for state in states)


if __name__ == "__main__":
    model = Pendulum()
    initial = (0.3, 0.0)
    results = []
    for dt, steps in ((0.02, 100), (0.005, 400)):
        states = simulate(model, initial, dt, steps)
        results.append({"dt_s": dt, "duration_s": dt * steps, "end_state": states[-1],
                        "max_energy_error_j": max_energy_error(model, states)})
    print(json.dumps(results, indent=2))
