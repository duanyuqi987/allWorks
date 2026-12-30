"""在私有 ROS 图中生成恒定的虚拟温度消息。"""

import rclpy
from sensor_msgs.msg import Temperature

from demo import FRAME, TOPIC


def main():
    """启动定频发布，消息包含仿真帧标记和有效时间。"""
    rclpy.init()
    node = rclpy.create_node("p133_temperature_sensor")
    output = node.create_publisher(Temperature, TOPIC, 10)

    def send():
        """发送一条确定性的模拟传感器消息。"""
        data = Temperature(temperature=21.75, variance=0.04)
        data.header.frame_id = FRAME
        data.header.stamp = node.get_clock().now().to_msg()
        output.publish(data)

    node.create_timer(0.2, send)
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == "__main__":
    main()
