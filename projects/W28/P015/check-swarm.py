"""记录官方十机软件仿真中的共享计划、时钟和机间距离。"""

from itertools import combinations
import json
import math
from pathlib import Path
import time

import rclpy
from nav_msgs.msg import Odometry
from traj_utils.msg import Bspline


class SwarmObservation:
    """用同一时刻附近的里程计观察十个软件实例。"""

    def __init__(self):
        self.latest = {}
        self.start = {}
        self.ids = set()
        self.broadcasts = 0
        self.planned_again = False
        self.minimum = math.inf
        self.spread = 0.0

    def accept(self, drone, message):
        """按编号保存有限坐标及该坐标对应的 ROS 时间。"""
        pose = message.pose.pose.position
        xyz = (pose.x, pose.y, pose.z)
        assert all(math.isfinite(value) for value in xyz)
        stamp = message.header.stamp.sec + message.header.stamp.nanosec / 1e9
        self.start.setdefault(drone, xyz)
        self.latest[drone] = stamp, xyz

    def broadcast(self, message):
        """记录真实发布到共享样条主题的规划器编号。"""
        if message.drone_id in self.ids:
            self.planned_again = True
        self.ids.add(message.drone_id)
        self.broadcasts += 1

    def measure_distances(self):
        """仅以跨度不超过 0.25 秒的十机样本计算最近距离。"""
        if len(self.latest) != 10:
            return
        stamps, positions = zip(*self.latest.values())
        spread = max(stamps) - min(stamps)
        if spread <= 0.25:
            self.spread = max(self.spread, spread)
            self.minimum = min(self.minimum, *(math.dist(a, b) for a, b in combinations(positions, 2)))

    def result(self):
        """汇报实测范围、消息计数及采样时钟跨度。"""
        return {
            "odometry_ids": sorted(self.latest), "broadcast_ids": sorted(self.ids),
            "broadcasts": self.broadcasts, "has_repeated_plans": self.planned_again,
            "nearest_sampled_pair_m": None if math.isinf(self.minimum) else self.minimum,
            "max_clock_spread_s": self.spread,
            "moving_ids": [key for key, (_, point) in sorted(self.latest.items())
                           if math.dist(point, self.start[key]) >= 0.3],
        }


def observe(node, observation):
    """订阅官方仿真的十路里程计和广播规划。"""
    for index in range(10):
        node.create_subscription(Odometry, f"/drone_{index}_visual_slam/odom",
                                 lambda message, drone=index: observation.accept(drone, message), 10)
    node.create_subscription(Bspline, "/broadcast_bspline", observation.broadcast, 40)
    deadline = time.monotonic() + 36
    while time.monotonic() < deadline:
        rclpy.spin_once(node, timeout_sec=0.1)
        observation.measure_distances()


def main():
    """落盘测量，并校验活跃规划与源时钟。"""
    rclpy.init()
    node = rclpy.create_node("allworks_p015_swarm")
    observation = SwarmObservation()
    try:
        observe(node, observation)
        data = observation.result()
        output = json.dumps(data)
        Path("metrics.json").write_text(output + "\n")
        print(output, flush=True)
        assert len(data["odometry_ids"]) == 10 and len(data["broadcast_ids"]) >= 2, data
        assert len(data["moving_ids"]) >= 2 and data["has_repeated_plans"], data
        assert data["nearest_sampled_pair_m"] is not None, data
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == "__main__":
    main()
