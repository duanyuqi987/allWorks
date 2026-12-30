"""记录并回放合成关节、仿真时钟和 TF，检查时间同步及超时门控。"""

import json
import os
from pathlib import Path
import time
import unittest

from builtin_interfaces.msg import Time
from geometry_msgs.msg import TransformStamped
import rclpy
from rclpy.serialization import deserialize_message, serialize_message
from rclpy.time import Time as RclTime
from rosgraph_msgs.msg import Clock
import rosbag2_py
from std_msgs.msg import Float64
from tf2_msgs.msg import TFMessage
from tf2_ros import Buffer, TransformListener


TOPICS = {"/clock": ("rosgraph_msgs/msg/Clock", Clock),
          "/tf": ("tf2_msgs/msg/TFMessage", TFMessage),
          "/allworks_w03/state": ("std_msgs/msg/Float64", Float64)}


def candidate(position, stamp_ns, now_ns):
    """只对 100 ms 内的当前状态计算一个受限的虚拟位置增量。"""
    if not 0 <= now_ns - stamp_ns <= 100_000_000:
        return None
    return min(0.2, max(-0.2, 0.3 * (1.0 - position)))


def write_bag(path):
    """用 SQLite/CDR 写三个连续仿真采样的时钟、关节位置和 TF。"""
    writer = rosbag2_py.SequentialWriter()
    writer.open(rosbag2_py.StorageOptions(uri=str(path), storage_id="sqlite3"),
                rosbag2_py.ConverterOptions("cdr", "cdr"))
    for name, (kind, _) in TOPICS.items():
        writer.create_topic(rosbag2_py.TopicMetadata(name=name, type=kind, serialization_format="cdr"))
    for index in range(3):
        offset = index * 50_000_000
        stamp = Time(sec=10, nanosec=offset)
        tf = TransformStamped()
        tf.header.stamp = stamp
        tf.header.frame_id = "virtual_base"
        tf.child_frame_id = "virtual_link"
        tf.transform.translation.x = 0.05 * index
        tf.transform.rotation.w = 1.0
        payloads = [Clock(clock=stamp), TFMessage(transforms=[tf]), Float64(data=float(index) * 0.2)]
        for topic, payload in zip(TOPICS, payloads):
            writer.write(topic, serialize_message(payload), 10_000_000_000 + offset)


def replay(path, node):
    """用真实 ROS 发布者按存储时间从 rosbag2 读出并发布样本。"""
    reader = rosbag2_py.SequentialReader()
    reader.open(rosbag2_py.StorageOptions(uri=str(path), storage_id="sqlite3"),
                rosbag2_py.ConverterOptions("cdr", "cdr"))
    publishers = {topic: node.create_publisher(kind, topic, 10) for topic, (_, kind) in TOPICS.items()}
    until = time.monotonic() + 5
    while min(pub.get_subscription_count() for pub in publishers.values()) < 1:
        if time.monotonic() >= until:
            raise RuntimeError("local subscriptions did not match")
        rclpy.spin_once(node, timeout_sec=0.05)
    records = []
    while reader.has_next():
        topic, data, stamp = reader.read_next()
        publishers[topic].publish(deserialize_message(data, TOPICS[topic][1]))
        records.append((topic, stamp))
        rclpy.spin_once(node, timeout_sec=0.05)
    return records


class ReplayTests(unittest.TestCase):
    """覆盖 rosbag、DDS、TF2 时间与旧状态舍弃。"""

    def test_replay(self):
        """从实际收到的时钟反查同一时间的 TF 并检查状态顺序。"""
        output = Path(os.environ["EW_RUN_DIR"])
        bag = output / "joint_bag"
        write_bag(bag)
        rclpy.init()
        node = rclpy.create_node("allworks_w03_replay")
        buffer = Buffer()
        listener = TransformListener(buffer, node)
        clocks, positions = [], []
        node.create_subscription(Clock, "/clock", clocks.append, 10)
        node.create_subscription(Float64, "/allworks_w03/state", positions.append, 10)
        try:
            records = replay(bag, node)
            deadline = time.monotonic() + 5
            stamp = RclTime(seconds=10, nanoseconds=100_000_000)
            while time.monotonic() < deadline:
                if len(clocks) == 3 and len(positions) == 3 and buffer.can_transform(
                    "virtual_base", "virtual_link", stamp
                ):
                    break
                rclpy.spin_once(node, timeout_sec=0.05)
            self.assertEqual(len(records), 9)
            self.assertEqual([m.clock.nanosec for m in clocks], [0, 50_000_000, 100_000_000])
            self.assertEqual([m.data for m in positions], [0., 0.2, 0.4])
            transform = buffer.lookup_transform("virtual_base", "virtual_link", stamp)
            self.assertEqual(transform.header.stamp, clocks[-1].clock)
            self.assertAlmostEqual(transform.transform.translation.x, 0.1)
            metrics = {"messages": len(records), "clock_samples": len(clocks),
                       "position_samples": len(positions), "last_tf_x_m": 0.1}
            (output / "metrics.json").write_text(json.dumps(metrics) + "\n")
            print(json.dumps(metrics))
        finally:
            listener.unregister()
            node.destroy_node()
            rclpy.shutdown()

    def test_timeout(self):
        """校验新鲜、过期和来自未来的数据三种边界。"""
        self.assertEqual(candidate(0.0, 10, 50_000_010), 0.2)
        self.assertIsNone(candidate(0.0, 10, 100_000_011))
        self.assertIsNone(candidate(0.0, 10, 9))


if __name__ == "__main__":
    unittest.main(verbosity=2)
