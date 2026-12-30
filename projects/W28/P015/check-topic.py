#!/usr/bin/env python3
"""Check live simulated ROS 2 odometry, trajectory, and control outputs."""

import json
import math
import time

import rclpy
from nav_msgs.msg import Odometry
from quadrotor_msgs.msg import PositionCommand
from sensor_msgs.msg import PointCloud2
from traj_utils.msg import Bspline


def position_tuple(point):
    """Return finite x, y, z coordinates."""
    coords = [point.x, point.y, point.z]
    assert all(math.isfinite(p) for p in coords), coords
    return coords


def collect(node, timeout):
    """Wait for simulator nodes and validate the software-only planning chain."""
    result = {"cloud_points": 0, "path_controls": 0, "commands": [], "odometry": []}
    subscriptions = [
        node.create_subscription(PointCloud2, "/map_generator/global_cloud",
                                 lambda msg: result.update(cloud_points=msg.width * msg.height), 10),
        node.create_subscription(Bspline, "/drone_0_planning/bspline",
                                 lambda msg: result.update(path_controls=len(msg.pos_pts)), 10),
        node.create_subscription(PositionCommand, "/drone_0_planning/pos_cmd",
                                 lambda msg: result["commands"].append(position_tuple(msg.position)), 10),
        node.create_subscription(Odometry, "/drone_0_visual_slam/odom",
                                 lambda msg: result["odometry"].append(position_tuple(msg.pose.pose.position)), 10),
    ]
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        rclpy.spin_once(node, timeout_sec=0.15)
        if len(result["commands"]) >= 10 and result["cloud_points"] and result["path_controls"] >= 4:
            if len(result["odometry"]) >= 3 and math.dist(*result["odometry"][-2:]) > 1e-6:
                break
    for sub in subscriptions:
        node.destroy_subscription(sub)
    return result


def main():
    """Report counts and displacements with an exit code suitable for regression."""
    rclpy.init()
    node = rclpy.create_node("allworks_w28_p015_probe")
    try:
        result = collect(node, 26)
        cmds = result.pop("commands")
        odom = result.pop("odometry")
        result.update(commands=len(cmds), odometry=len(odom),
                      first_odom=odom[0] if odom else None, last_odom=odom[-1] if odom else None,
                      first_command=cmds[0] if cmds else None, last_command=cmds[-1] if cmds else None)
        print(json.dumps(result))
        assert len(cmds) >= 10 and len(odom) >= 3 and result["cloud_points"] > 0, result
        assert result["path_controls"] >= 4 and math.dist(odom[0], odom[-1]) > 1e-6, result
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()
