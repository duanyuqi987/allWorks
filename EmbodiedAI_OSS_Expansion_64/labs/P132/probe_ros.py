"""确认本地桥的 TCP 端口和只读 ROS 2 API 已就绪。"""

import json
from os import environ
from pathlib import Path
import socket
from time import monotonic, sleep

import rclpy
from rosapi_msgs.srv import GetROSVersion


def wait_for_bridge():
    """等待隔离命名空间内的 WebSocket TCP 监听。"""
    deadline = monotonic() + 20
    while monotonic() < deadline:
        try:
            with socket.create_connection(("127.0.0.1", 9090), timeout=0.3):
                return
        except OSError:
            sleep(0.1)
    raise RuntimeError("rosbridge 未在 20 秒内监听回环接口")


def check_graph():
    """查询 rosapi 版本并核实合成发布节点出现。"""
    rclpy.init()
    node = rclpy.create_node("p132_readiness")
    try:
        client = node.create_client(GetROSVersion, "/rosapi/get_ros_version")
        assert client.wait_for_service(timeout_sec=15)
        request = client.call_async(GetROSVersion.Request())
        rclpy.spin_until_future_complete(node, request, timeout_sec=7)
        assert request.done() and request.result().version == 2
        assert request.result().distro == "humble"
        deadline = monotonic() + 8
        while node.count_publishers("/p132/diagnostics") < 1:
            assert monotonic() < deadline
            sleep(0.1)
        return {"ros_version": request.result().version, "distro": request.result().distro,
                "synthetic_publisher_count": node.count_publishers("/p132/diagnostics")}
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == "__main__":
    wait_for_bridge()
    status = check_graph()
    Path(environ["EW_RUN_DIR"], "ros-readiness.json").write_text(json.dumps(status, indent=2) + "\n")
    print(json.dumps(status))
