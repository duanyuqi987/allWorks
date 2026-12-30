"""验证 Gazebo 差速里程计、TF 和仿真时钟的数据契约。"""

from dataclasses import asdict, dataclass
from math import dist, isclose, isfinite
import json


NANOSECONDS = 1_000_000_000


@dataclass(frozen=True)
class PoseSample:
    """以仿真纳秒、米和单位四元数保存一个坐标变换。"""

    stamp_ns: int
    parent: str
    child: str
    position_m: tuple[float, float, float]
    quaternion_xyzw: tuple[float, float, float, float]


def check_pose(sample):
    """拒绝缺少坐标系、非法时间或非有限的位姿。"""
    if sample.stamp_ns < 0 or not sample.parent or not sample.child or sample.parent == sample.child:
        raise ValueError("位姿的时间或坐标系无效")
    if not all(isfinite(value) for value in (*sample.position_m, *sample.quaternion_xyzw)):
        raise ValueError("位姿含非有限值")
    squared_norm = sum(value * value for value in sample.quaternion_xyzw)
    if not isclose(squared_norm, 1.0, abs_tol=1e-5):
        raise ValueError("位姿的四元数不是单位四元数")


def compare_odometry_and_tf(odometry, transform):
    """同一对坐标系、同一时刻的里程计与 TF 应表示同一位姿。"""
    check_pose(odometry)
    check_pose(transform)
    if (odometry.parent, odometry.child, odometry.stamp_ns) != (
        transform.parent, transform.child, transform.stamp_ns
    ):
        raise ValueError("里程计和 TF 的坐标系或时间戳不一致")
    if dist(odometry.position_m, transform.position_m) > 1e-6:
        raise ValueError("里程计和 TF 的平移不一致")
    opposite = tuple(-value for value in transform.quaternion_xyzw)
    if min(dist(odometry.quaternion_xyzw, transform.quaternion_xyzw), dist(odometry.quaternion_xyzw, opposite)) > 1e-6:
        raise ValueError("里程计和 TF 的旋转不一致")


def clock_step_ns(previous_ns, current_ns):
    """计算仿真时钟增量，重复时间允许，倒退时间拒绝。"""
    if not 0 <= previous_ns <= current_ns:
        raise ValueError("仿真时钟倒退或时间戳无效")
    return current_ns - previous_ns


def check_freshness(clock_ns, pose_ns, max_age_ns):
    """只使用在容许年龄内且未超前仿真时钟的位姿。"""
    age_ns = clock_step_ns(pose_ns, clock_ns)
    if age_ns > max_age_ns:
        raise ValueError("位姿时间戳已过期")
    return age_ns


if __name__ == "__main__":
    sample = PoseSample(NANOSECONDS, "vehicle/odom", "vehicle/base", (0.5, 0.0, 0.0), (0.0, 0.0, 0.0, 1.0))
    compare_odometry_and_tf(sample, sample)
    age = check_freshness(NANOSECONDS + 20_000_000, sample.stamp_ns, 100_000_000)
    print(json.dumps({"mode": "offline", "pose": asdict(sample), "age_ns": age}))
