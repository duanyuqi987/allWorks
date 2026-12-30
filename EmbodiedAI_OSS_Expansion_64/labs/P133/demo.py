"""为课程代理限制工具清单并核对合成传感器输出。"""

import json
from math import isfinite


NODE = "/p133_temperature_sensor"
TOPIC = "/p133/temperature"
FRAME = "p133_sim"
TYPE = "sensor_msgs/msg/Temperature"
TOOLS = ("list_sensor_nodes", "list_sensor_topics", "read_sensor_temperature")


def validate_tool(name, arguments):
    """拒绝未登记工具与本课无需的参数。"""
    if name not in TOOLS or arguments != {}:
        raise ValueError("课程代理只允许固定的传感器读取")


def validate_sample(sample):
    """从已确认仿真帧的状态中提取有限温度与非负方差。"""
    if not isinstance(sample, dict):
        raise ValueError("缺少诊断消息")
    header = sample.get("header")
    if not isinstance(header, dict) or header.get("frame_id") != FRAME:
        raise ValueError("传感器消息来源不符")
    temperature, variance = sample.get("temperature"), sample.get("variance")
    if any(type(value) not in (int, float) or not isfinite(value) for value in (temperature, variance)):
        raise ValueError("温度或方差无效")
    if variance < 0:
        raise ValueError("方差超出允许范围")
    return {"frame": FRAME, "temperature_c": temperature, "variance": variance}


if __name__ == "__main__":
    validate_tool("read_sensor_temperature", {})
    print(json.dumps(validate_sample({"header": {"frame_id": FRAME}, "temperature": 21.75, "variance": 0.04})))
