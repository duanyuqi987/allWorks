"""通过真实 MCP stdio 与隔离 ROS 2 图验证节点、话题和单帧诊断。"""

import asyncio
import json
from os import environ
from pathlib import Path
import sys

from fastmcp import Client
from fastmcp.client.transports import StdioTransport
from fastmcp.exceptions import ToolError

from demo import MSG_TYPE, TOOLS, TOPIC, validate_graph


async def call(client, name, **args):
    """提取工具结果中的字典，并让错误在调用端可审计。"""
    reply = await client.call_tool(name, args)
    if reply.structured_content:
        return reply.structured_content
    return json.loads(reply.content[0].text)


async def read_diagnostics(client):
    """读取一个合成诊断样本及非负顺序号。"""
    result = await call(client, "subscribe_once", topic=TOPIC, msg_type=MSG_TYPE,
                        timeout=5.0, expects_image="false")
    message = result["msg"]
    status, = message["status"]
    assert status["level"] in (0, "\x00") and status["message"] == "ready"
    assert status["hardware_id"] == "p132-sim" and status["name"] == "p132/synthetic"
    values = {item["key"]: item["value"] for item in status["values"]}
    assert values["source"] == "synthetic" and int(values["sequence"]) >= 0
    assert message["header"]["stamp"]["sec"] > 0
    return int(values["sequence"])


async def check_graph(client):
    """检查枚举和节点关联对应到真实合成发布者。"""
    nodes = await call(client, "get_nodes")
    topics = await call(client, "get_topics")
    validate_graph(nodes, topics)
    assert set(topics["topics"]) == {TOPIC}
    result_type = await call(client, "get_topic_type", topic=TOPIC)
    assert result_type["type"] == MSG_TYPE
    details = await call(client, "get_topic_details", topic=TOPIC)
    assert details["type"] == MSG_TYPE
    assert details["publishers"] == ["/p132_diagnostics"]
    node = await call(client, "get_node_details", node="/p132_diagnostics")
    assert TOPIC in node["publishers"]
    return nodes, topics, details


async def verify_rejections(client):
    """验证空参数、请求越界与未注册的发布工具都被拒绝。"""
    assert "error" in await call(client, "get_topic_type", topic="")
    outside = await call(client, "get_topic_type", topic="/p132/unlisted")
    assert "error" in outside
    try:
        await client.call_tool("publish_once", {})
    except ToolError as exc:
        assert "publish_once" in str(exc)
    else:
        raise AssertionError("发布工具不应在该会话中可用")


async def exercise(mode):
    """通过子进程协议证明只读服务实际访问隔离 ROS 图。"""
    keys = ("PATH", "PYTHONPATH", "EW_RUN_DIR", "NO_PROXY", "no_proxy", "TMPDIR", "XDG_CACHE_HOME")
    transport = StdioTransport(command=sys.executable,
                               args=["-B", "-s", str(Path(__file__).with_name("readonly_server.py"))],
                               env={key: environ[key] for key in keys})
    async with Client(transport) as client:
        tools = await client.list_tools()
        assert {item.name for item in tools} == TOOLS
        assert all(item.annotations.readOnlyHint is True for item in tools)
        nodes, topics, details = await check_graph(client)
        sequence = await read_diagnostics(client)
        result = {"tools": sorted(TOOLS), "nodes": nodes["nodes"], "topics": topics["topics"],
                  "publishers": details["publishers"], "sequence": sequence}
        if mode == "contract":
            await verify_rejections(client)
            later = await read_diagnostics(client)
            assert later > sequence
            result.update(later_sequence=later, rejected_cases=3)
        return result


if __name__ == "__main__":
    mode = sys.argv[1]
    result = asyncio.run(exercise(mode))
    Path(environ["EW_RUN_DIR"], "mcp-result.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result))
