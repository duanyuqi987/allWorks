"""在隔离的 ROS 2 图里发布合成诊断消息。"""

from itertools import count

from diagnostic_msgs.msg import DiagnosticArray, DiagnosticStatus, KeyValue
import rclpy


TOPIC = "/p132/diagnostics"
NODE = "p132_diagnostics"


def make_sample(stamp, sequence):
    """生成只含演示标记、顺序号和时钟的诊断状态。"""
    status = DiagnosticStatus(
        level=DiagnosticStatus.OK, name="p132/synthetic", message="ready", hardware_id="p132-sim",
        values=[KeyValue(key="source", value="synthetic"), KeyValue(key="sequence", value=str(sequence))],
    )
    message = DiagnosticArray(status=[status])
    message.header.stamp = stamp
    return message


def main():
    """按固定频率发送合成消息，并释放 ROS 资源。"""
    rclpy.init()
    node = rclpy.create_node(NODE)
    publisher = node.create_publisher(DiagnosticArray, TOPIC, 10)
    sequence = count()
    node.create_timer(0.125, lambda: publisher.publish(make_sample(node.get_clock().now().to_msg(), next(sequence))))
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == "__main__":
    main()
