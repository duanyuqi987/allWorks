"""用标准库演示单个球体的垂直落体及地面法向约束。"""

import json
import math
from dataclasses import dataclass


GRAVITY_MPS2 = 9.81


@dataclass(frozen=True)
class VerticalState:
    """球心高度、竖直速度和本步的平台接触标记。"""

    height_m: float
    speed_mps: float = 0.0
    in_contact: bool = False


def step(state: VerticalState, dt: float, radius_m: float, restitution: float) -> VerticalState:
    """先积分重力，再以投影和恢复系数处理刚性平面的法向速度。"""
    if not math.isfinite(dt) or dt <= 0.0:
        raise ValueError("步长必须为有限正数")
    if not 0.0 < radius_m <= state.height_m or not 0.0 <= restitution <= 1.0:
        raise ValueError("半径、初始球心高度或恢复系数超出范围")
    speed = state.speed_mps - GRAVITY_MPS2 * dt
    height = state.height_m + speed * dt
    if height <= radius_m:
        return VerticalState(radius_m, -restitution * speed, in_contact=True)
    return VerticalState(height, speed)


def simulate_drop(dt: float, steps: int, radius_m: float = 0.05) -> dict:
    """释放 1 m 高的小球，记录完全非弹性碰撞时刻及末状态。"""
    state = VerticalState(1.0)
    first_contact_s = None
    for tick in range(1, steps + 1):
        state = step(state, dt, radius_m, restitution=0.0)
        if state.in_contact and first_contact_s is None:
            first_contact_s = tick * dt
    return {"first_contact_s": first_contact_s, "end_height_m": state.height_m,
            "end_speed_mps": state.speed_mps}


if __name__ == "__main__":
    print(json.dumps(simulate_drop(dt=1.0 / 240.0, steps=480), indent=2))
