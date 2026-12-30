"""仅在 stdio 提供固定源码中的六个只读节点与话题工具。"""

import asyncio
import json
from os import environ
from pathlib import Path

from fastmcp import FastMCP
from ros_mcp.tools.nodes import register_node_tools
from ros_mcp.tools.topics import register_topic_tools
from ros_mcp.utils.rosapi_types import detect_rosapi_types, get_distro, get_ros_version
from ros_mcp.utils.websocket import WebSocketManager

from demo import TOOLS, validate_operation


class DiagnosticSocket(WebSocketManager):
    """在 WebSocket 发包前验证操作及目标，并保留安全审计记录。"""

    def send(self, message):
        """向桥转发配置内的查询和订阅，其余操作在本地拒绝。"""
        trace = Path(environ["EW_RUN_DIR"], "requests.jsonl")
        item = {"op": message.get("op"), "target": message.get("service", message.get("topic"))}
        try:
            validate_operation(message)
        except ValueError as exc:
            with trace.open("a") as stream:
                stream.write(json.dumps({**item, "allowed": False}) + "\n")
            return str(exc)
        with trace.open("a") as stream:
            stream.write(json.dumps({**item, "allowed": True}) + "\n")
        return super().send(message)


async def make_server():
    """用上游实现注册入口，再按会话白名单裁剪工具。"""
    connection = DiagnosticSocket("127.0.0.1", 9090, default_timeout=5.0)
    detect_rosapi_types(connection)
    assert get_ros_version().value == "ros2" and get_distro() == "humble"
    server = FastMCP("p132-diagnostic-reader")
    register_node_tools(server, connection)
    register_topic_tools(server, connection)
    for name in set(await server.get_tools()) - TOOLS:
        server.remove_tool(name)
    retained = await server.get_tools()
    assert set(retained) == TOOLS
    assert all(tool.annotations.readOnlyHint is True for tool in retained.values())
    return server


if __name__ == "__main__":
    asyncio.run(make_server()).run(transport="stdio", show_banner=False)
