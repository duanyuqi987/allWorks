"""用仿真里程计测量官方单机路线的四个航点。"""

import json
import math
from pathlib import Path
import time

import rclpy
from nav_msgs.msg import Odometry
from sensor_msgs.msg import PointCloud2
from traj_utils.msg import Bspline


WAYPOINTS = [(15.0, 0.0, 1.0), (-15.0, 0.0, 1.0)] * 2
ARRIVAL_RADIUS_METERS = 0.65


class FlightObservation:
    """收集规划消息、里程计与逐航点的实际到达位置。"""

    def __init__(self):
        self.started = time.monotonic()
        self.cloud_points = 0
        self.trajectories = 0
        self.samples = 0
        self.arrivals = []
        self.previous = None
        self.travel_meters = 0.0
        self.last_velocity = None
        self.close_count = 0

    def observe_odometry(self, message):
        """连续五帧进入当前航点球后记录到达位置。"""
        point = message.pose.pose.position
        position = (point.x, point.y, point.z)
        assert all(math.isfinite(value) for value in position), position
        if self.previous is not None:
            self.travel_meters += math.dist(self.previous, position)
        self.previous = position
        velocity = message.twist.twist.linear
        self.last_velocity = math.hypot(velocity.x, velocity.y, velocity.z)
        self.samples += 1
        ordinal = len(self.arrivals)
        if ordinal == len(WAYPOINTS):
            return
        distance = math.dist(position, WAYPOINTS[ordinal])
        self.close_count = self.close_count + 1 if distance <= ARRIVAL_RADIUS_METERS else 0
        if self.close_count == 5:
            self.arrivals.append({
                "goal": WAYPOINTS[ordinal], "position": position, "error_m": distance,
                "elapsed_s": time.monotonic() - self.started,
            })
            self.close_count = 0

    def observe_cloud(self, message):
        """记录已出现的最大地图点数。"""
        self.cloud_points = max(self.cloud_points, message.width * message.height)

    def observe_trajectory(self, _message):
        """记录上游规划器确实发布过样条。"""
        self.trajectories += 1

    def result(self):
        """返回本轮实测数据，可在部分到达时诊断。"""
        return {
            "cloud_points": self.cloud_points, "planned_trajectories": self.trajectories,
            "odometry_samples": self.samples, "travel_m": self.travel_meters,
            "waypoints": self.arrivals, "final_position": self.previous,
            "final_speed_m_s": self.last_velocity,
        }


def collect(node, observed):
    """在隔离仿真中监听四个航点，保留终点附近的速度。"""
    node.create_subscription(PointCloud2, "/map_generator/global_cloud", observed.observe_cloud, 10)
    node.create_subscription(Bspline, "/drone_0_planning/bspline", observed.observe_trajectory, 10)
    node.create_subscription(Odometry, "/drone_0_visual_slam/odom", observed.observe_odometry, 10)
    deadline = time.monotonic() + 180
    while time.monotonic() < deadline:
        rclpy.spin_once(node, timeout_sec=0.1)
        if len(observed.arrivals) == len(WAYPOINTS):
            deadline = min(deadline, observed.started + observed.arrivals[-1]["elapsed_s"] + 1.0)


def main():
    """留下运行证据，并要求官方四个航点依次到达。"""
    rclpy.init()
    node = rclpy.create_node("allworks_p015_waypoints")
    observed = FlightObservation()
    try:
        collect(node, observed)
        metrics = observed.result()
        report = json.dumps(metrics)
        Path("waypoints.json").write_text(report + "\n")
        print(report)
        assert len(observed.arrivals) == len(WAYPOINTS), metrics
        assert observed.cloud_points > 0 and observed.trajectories > 0, metrics
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()
