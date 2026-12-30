"""用两轮角位移计算平面里程计，并为课程实验注入固定种子的编码器噪声。"""

from dataclasses import asdict, dataclass
import json
from math import cos, isfinite, sin
from random import Random


@dataclass(frozen=True)
class WheelGeometry:
    """车轮半径与轮距，单位为米。"""

    radius_m: float
    separation_m: float

    def __post_init__(self):
        """拒绝零轮距、负半径和非有限参数。"""
        if not all(isfinite(value) and value > 0 for value in (self.radius_m, self.separation_m)):
            raise ValueError("车轮半径和轮距必须为有限正值")


@dataclass(frozen=True)
class Pose2D:
    """平面世界坐标和航向角，单位为米和弧度。"""

    x_m: float = 0.0
    y_m: float = 0.0
    heading_rad: float = 0.0


def integrate_wheel_step(pose, geometry, left_rad, right_rad):
    """根据一步内的轮角增量做常曲率积分，原始位姿保持可复用。"""
    if not all(isfinite(value) for value in (left_rad, right_rad)):
        raise ValueError("轮角增量必须有限")
    left = left_rad * geometry.radius_m
    right = right_rad * geometry.radius_m
    distance = 0.5 * (left + right)
    turn = (right - left) / geometry.separation_m
    half_turn = 0.5 * turn
    chord = distance if abs(half_turn) < 1e-12 else distance * sin(half_turn) / half_turn
    mid_heading = pose.heading_rad + half_turn
    return Pose2D(pose.x_m + chord * cos(mid_heading), pose.y_m + chord * sin(mid_heading), pose.heading_rad + turn)


def perturb_wheel_step(left_rad, right_rad, rng, sigma_rad):
    """向两侧的轮角增量独立叠加合成零均值高斯噪声。"""
    if not isfinite(sigma_rad) or sigma_rad < 0:
        raise ValueError("标准差必须是有限非负值")
    return left_rad + rng.gauss(0.0, sigma_rad), right_rad + rng.gauss(0.0, sigma_rad)


def run_offline():
    """离线演示一段直行及等轮速条件下的噪声偏差。"""
    geometry = WheelGeometry(0.032, 0.136)
    clean = noisy = Pose2D()
    rng = Random(102)
    for _ in range(100):
        clean = integrate_wheel_step(clean, geometry, 0.112, 0.112)
        noise = perturb_wheel_step(0.112, 0.112, rng, 0.015)
        noisy = integrate_wheel_step(noisy, geometry, *noise)
    return {"mode": "offline", "seed": 102, "steps": 100, "clean": asdict(clean), "noisy": asdict(noisy)}


if __name__ == "__main__":
    print(json.dumps(run_offline()))
