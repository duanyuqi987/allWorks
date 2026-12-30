"""执行固定源码的 ROSA 只读工具和本地脚本模型链路。"""

import json
from inspect import getfile
from os import environ
from pathlib import Path
import sys

from langchain_core.language_models import BaseChatModel
from langchain_core.messages import AIMessage, ToolMessage
from langchain_core.outputs import ChatGeneration, ChatResult
from langchain_core.tools import tool
from rosa import ROSA
from rosa.tools.ros2 import HAS_RCLPY, ros2_node_list, ros2_topic_echo, ros2_topic_info, ros2_topic_list
import yaml

from demo import NODE, TOPIC, TOOLS, TYPE, validate_sample, validate_tool


@tool
def list_sensor_nodes() -> dict:
    """列出合成温度传感器的节点。"""
    validate_tool("list_sensor_nodes", {})
    result = ros2_node_list.invoke({"pattern": "^" + NODE + "$"})
    assert result == {"nodes": [NODE]}
    return result


@tool
def list_sensor_topics() -> dict:
    """列出合成温度传感器的话题及接口类型。"""
    validate_tool("list_sensor_topics", {})
    result = ros2_topic_list.invoke({"pattern": "^" + TOPIC + "$"})
    assert result == {"topics": [TOPIC]}
    details = ros2_topic_info.invoke({"topics": [TOPIC]})[TOPIC]
    assert f"Type: {TYPE}" in details and "Publisher count: 1" in details
    return {**result, "type": TYPE, "publisher_count": 1}


@tool
def read_sensor_temperature() -> dict:
    """从固定的合成话题读取一帧真实的 ROS 温度消息。"""
    validate_tool("read_sensor_temperature", {})
    result = ros2_topic_echo.invoke({"topic": TOPIC, "count": 1, "return_echoes": True, "delay": 0.0, "timeout": 3.0})
    payload, = result["echoes"]
    sample, = [document for document in yaml.safe_load_all(payload) if document]
    assert sample["header"]["stamp"]["sec"] > 0
    return validate_sample(sample)


class SensorQueryRosa(ROSA):
    """用 ROSA 原有执行器运行固定的三个读取工具。"""

    def _get_tools(self, ros_version, packages, tools, blacklist):
        """保留 ROSA 的构建路径，将模型可见工具固定为课程读取项。"""
        inventory = super()._get_tools(ros_version, None, None, None)
        inventory.get_tools()[:] = [list_sensor_nodes, list_sensor_topics, read_sensor_temperature]
        return inventory


class ScriptedModel(BaseChatModel):
    """给定确定性的工具调用顺序，不访问模型服务。"""

    denied_case: bool = False

    @property
    def _llm_type(self):
        """在跟踪中标记脚本模型。"""
        return "p133-local-script"

    def bind_tools(self, tools, **kwargs):
        """在构建代理时检查完整的实际工具注册表。"""
        assert tuple(tool.name for tool in tools) == TOOLS
        return self

    def _generate(self, messages, stop=None, run_manager=None, **kwargs):
        """生成一个读取批次，随后将真实工具结果交还调用者。"""
        observed = {item.tool_call_id: item.content for item in messages if isinstance(item, ToolMessage)}
        if observed:
            answer = self.final_message(observed)
        else:
            names = ("ros2_topic_pub",) if self.denied_case else TOOLS
            calls = [{"name": name, "id": name, "args": {}} for name in names]
            answer = AIMessage(content="", tool_calls=calls)
        return ChatResult(generations=[ChatGeneration(message=answer)])

    def final_message(self, observed):
        """返回实际工具结果，或保留代理拒绝未知工具的反馈。"""
        if self.denied_case:
            rejection = observed["ros2_topic_pub"]
            assert "not a valid tool" in rejection
            return AIMessage(content=json.dumps({"blocked_tool": "ros2_topic_pub", "agent_feedback": rejection}))
        assert set(observed) == set(TOOLS)
        payload = {name: json.loads(result) for name, result in observed.items()}
        return AIMessage(content=json.dumps(payload))


def run_scripted():
    """覆盖 ROSA 主入口从工具请求到真实 ROS 读取的往返链路。"""
    reader = SensorQueryRosa(ros_version=2, llm=ScriptedModel(), streaming=False, max_iterations=4)
    observed = json.loads(reader.invoke("读取合成传感器的节点、接口和温度。"))
    assert observed["list_sensor_nodes"] == {"nodes": [NODE]}
    assert observed["list_sensor_topics"]["type"] == TYPE
    assert observed["read_sensor_temperature"]["temperature_c"] == 21.75
    assert len(reader.chat_history) == 2
    invalid = SensorQueryRosa(ros_version=2, llm=ScriptedModel(denied_case=True), streaming=False, max_iterations=3)
    rejected = json.loads(invalid.invoke("验证未在注册表中的工具请求。"))
    assert rejected["blocked_tool"] == "ros2_topic_pub"
    return {"tool_names": TOOLS, "model": "local_script", "observed": observed, "negative": rejected}


def run_tools():
    """单独执行固定上游函数，得到对照的真实数据。"""
    return {"nodes": list_sensor_nodes.invoke({}), "topics": list_sensor_topics.invoke({}),
            "sample": read_sensor_temperature.invoke({})}


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode not in ("official", "contract"):
        raise SystemExit("请选择 official 或 contract")
    result = run_scripted() if mode == "contract" else run_tools()
    result["ros_backend"] = "rclpy" if HAS_RCLPY else "ros2_cli"
    result["rosa_source"] = getfile(ROSA)
    Path(environ["EW_RUN_DIR"], "rosa-result.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result))
