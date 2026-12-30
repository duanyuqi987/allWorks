"""读取官方差速示例的 ROS 2 时钟、里程计和 TF，再发送隔离仿真的速度命令。"""

from collections import deque
from math import hypot, isfinite
from time import monotonic
import json

import rclpy
from geometry_msgs.msg import Twist
from nav_msgs.msg import Odometry
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rosgraph_msgs.msg import Clock
from tf2_msgs.msg import TFMessage

from demo import NANOSECONDS, PoseSample, check_freshness, clock_step_ns, compare_odometry_and_tf


MODEL = "/model/vehicle_blue"


def stamp_ns(stamp):
    """把 ROS 仿真时间转换为整数纳秒。"""
    return stamp.sec * NANOSECONDS + stamp.nanosec


def pose_sample(stamp, parent, child, position, orientation):
    """提取里程计和 TF 共有的字段，用同一份规则验证。"""
    return PoseSample(stamp_ns(stamp), parent, child, (position.x, position.y, position.z),
                      (orientation.x, orientation.y, orientation.z, orientation.w))


class BridgeProbe(Node):
    """持有测试节点的订阅数据，并按仿真时间戳对齐。"""

    def __init__(self):
        super().__init__("allworks_gazebo_bridge_probe")
        self.clock_ns = 0
        self.clock_updates = 0
        self.odometry = {}
        self.transforms = {}
        self.pairs = deque(maxlen=24)
        self.velocity = self.create_publisher(Twist, f"{MODEL}/cmd_vel", 10)
        self.create_subscription(Clock, "/clock", self.on_clock, qos_profile_sensor_data)
        self.create_subscription(Odometry, f"{MODEL}/odometry", self.on_odometry, qos_profile_sensor_data)
        self.create_subscription(TFMessage, "/tf", self.on_tf, qos_profile_sensor_data)

    def on_clock(self, message):
        """记录单调仿真时钟，每次实际时间推进计一次。"""
        current = stamp_ns(message.clock)
        self.clock_updates += int(clock_step_ns(self.clock_ns, current) > 0)
        self.clock_ns = current

    def on_odometry(self, message):
        """保存位姿和差速插件报告的前向速度。"""
        sample = pose_sample(message.header.stamp, message.header.frame_id, message.child_frame_id,
                             message.pose.pose.position, message.pose.pose.orientation)
        speed = message.twist.twist.linear.x
        if not isfinite(speed):
            raise ValueError("里程计速度含非有限值")
        self.odometry[sample.stamp_ns] = sample, speed
        self.match_pair(sample.stamp_ns)

    def on_tf(self, message):
        """保存 TF 中的变换并等待同一时间戳的里程计。"""
        for transform in message.transforms:
            sample = pose_sample(transform.header.stamp, transform.header.frame_id, transform.child_frame_id,
                                 transform.transform.translation, transform.transform.rotation)
            self.transforms[sample.stamp_ns] = sample
            self.match_pair(sample.stamp_ns)

    def match_pair(self, stamp):
        """检查两个话题的实际位姿和坐标系，并回收匹配的消息。"""
        if stamp in self.odometry and stamp in self.transforms:
            sample, speed = self.odometry.pop(stamp)
            compare_odometry_and_tf(sample, self.transforms.pop(stamp))
            self.pairs.append((sample, speed))

    def publish_velocity(self, speed):
        """在当前隔离 ROS 域向 Gazebo 发送单条 Twist。"""
        message = Twist()
        message.linear.x = speed
        self.velocity.publish(message)


def wait_for_data(node):
    """等桥接发现完成并取得基线匹配对。"""
    deadline = monotonic() + 12
    while monotonic() < deadline:
        rclpy.spin_once(node, timeout_sec=0.1)
        if node.clock_updates > 10 and node.pairs and node.velocity.get_subscription_count() > 0:
            return node.pairs[-1][0]
    raise RuntimeError(f"桥接未就绪 clock={node.clock_updates} pairs={len(node.pairs)}")


def command_for(node, speed, duration_ns):
    """以仿真时钟界定指令区间，以墙钟时间限制失败等待。"""
    finish_ns = node.clock_ns + duration_ns
    deadline = monotonic() + 12
    next_command = 0.0
    while node.clock_ns < finish_ns:
        if monotonic() > deadline:
            raise TimeoutError("仿真时钟未在预算内推进")
        if monotonic() >= next_command:
            node.publish_velocity(speed)
            next_command = monotonic() + 0.1
        rclpy.spin_once(node, timeout_sec=0.05)


def verify_motion(node, start):
    """核对前向位移、停止、时间新鲜度及重复收到的 TF 对。"""
    final, speed = node.pairs[-1]
    dx, dy = (final.position_m[i] - start.position_m[i] for i in range(2))
    displacement = hypot(dx, dy)
    assert len(node.pairs) >= 4 and node.clock_updates > 100
    assert final.stamp_ns > start.stamp_ns and dx > 0.5 and abs(dy) < 0.08
    assert abs(speed) < 0.05, f"停车后里程计速度为 {speed:.3f} m/s"
    lag_ns = check_freshness(node.clock_ns, final.stamp_ns, 1_200_000_000)
    return {"matched_pose_pairs": len(node.pairs), "clock_updates": node.clock_updates,
            "clock_ns": node.clock_ns, "last_odometry_ns": final.stamp_ns, "lag_ns": lag_ns,
            "parent_frame": final.parent, "child_frame": final.child, "displacement_m": displacement,
            "forward_m": dx, "lateral_m": dy, "stopped_speed_m_s": speed}


def main():
    """执行静止、直行、停车的隔离 ROS 2 样例。"""
    rclpy.init()
    node = BridgeProbe()
    try:
        start = wait_for_data(node)
        command_for(node, 0.4, 3 * NANOSECONDS)
        command_for(node, 0.0, 2 * NANOSECONDS)
        print(json.dumps(verify_motion(node, start)))
    finally:
        node.publish_velocity(0.0)
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()
