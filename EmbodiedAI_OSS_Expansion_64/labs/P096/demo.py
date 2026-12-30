"""以解析自由落体和摆杆机械能作离线参考。"""

import json
import math


GRAVITY = 9.81
INITIAL_HEIGHT = 1.0
BALL_RADIUS = 0.05
MASS = 1.0
LENGTH = 1.0
HINGE_INERTIA = MASS * LENGTH**2 + 0.001


def fall_state(time_s):
    """计算忽略接触时的高度和竖直速度，单位为米和米每秒。"""
    if not math.isfinite(time_s) or time_s < 0.0:
        raise ValueError("自由落体时间须是有限的非负值")
    return INITIAL_HEIGHT - 0.5 * GRAVITY * time_s**2, -GRAVITY * time_s


def pendulum_energy(angle_rad, angular_velocity_rad_s):
    """以摆最低点为势能零点，计算机械能，单位为焦耳。"""
    kinetic = 0.5 * HINGE_INERTIA * angular_velocity_rad_s**2
    return kinetic + MASS * GRAVITY * LENGTH * (1.0 - math.cos(angle_rad))


def step_count(duration_s, timestep_s):
    """验证正时长和步长，返回覆盖该时长的整数步数。"""
    if not all(math.isfinite(x) and x > 0 for x in (duration_s, timestep_s)):
        raise ValueError("时长和步长须是有限的正值")
    ratio = duration_s / timestep_s
    if not math.isfinite(ratio) or ratio < 1.0 or not math.isclose(ratio, round(ratio), rel_tol=1e-12):
        raise ValueError("时长须是步长的整数倍")
    return round(ratio)


if __name__ == "__main__":
    height, speed = fall_state(0.2)
    print(json.dumps({
        "level": "L0",
        "height_at_0_2_s_m": height,
        "velocity_at_0_2_s_m_s": speed,
        "ideal_contact_time_s": math.sqrt(2.0 * (INITIAL_HEIGHT - BALL_RADIUS) / GRAVITY),
        "pendulum_energy_at_0_8_rad_j": pendulum_energy(0.8, 0.0),
    }, indent=2))
