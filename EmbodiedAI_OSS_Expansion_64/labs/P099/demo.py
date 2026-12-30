"""用单自由度落体检查步长、首次触地和法向恢复系数。"""

from dataclasses import dataclass
import json
from math import isfinite, sqrt


GRAVITY = 9.81


@dataclass(frozen=True)
class Sample:
    """记录单步末尾的位置、法向速度和触地信息。"""

    time_s: float
    height_m: float
    velocity_m_s: float
    hit_ground: bool


def fall(height, radius, dt, steps, restitution):
    """以半隐式欧拉法积分球心运动，穿越地面时投影并反弹。"""
    if not all(isfinite(value) for value in (height, radius, dt, restitution)):
        raise ValueError("参数必须是有限数值")
    if height < radius or radius <= 0 or dt <= 0 or not 0 <= restitution <= 1:
        raise ValueError("初态、步长或恢复系数超出允许范围")
    if type(steps) is not int or steps <= 0:
        raise ValueError("步数必须是正整数")

    samples = []
    velocity = 0.0
    for step in range(1, steps + 1):
        velocity -= GRAVITY * dt
        height += velocity * dt
        hit_ground = height <= radius
        if hit_ground:
            height = radius
            velocity *= -restitution
        samples.append(Sample(step * dt, height, velocity, hit_ground))
    return samples


def example():
    """输出 0.5 米球心初态的首次触地时间与瞬时反弹速度。"""
    height, radius, dt = 0.5, 0.05, 0.005
    samples = fall(height, radius, dt, 100, 0.5)
    contact = next(sample for sample in samples if sample.hit_ground)
    analytic_time = sqrt(2.0 * (height - radius) / GRAVITY)
    return {
        "first_contact_s": contact.time_s,
        "continuous_contact_s": analytic_time,
        "contact_time_error_s": abs(contact.time_s - analytic_time),
        "rebound_velocity_m_s": contact.velocity_m_s,
    }


if __name__ == "__main__":
    print(json.dumps(example(), indent=2))
