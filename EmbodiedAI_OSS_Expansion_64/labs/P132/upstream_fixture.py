"""为原上游 pytest 用例提供已经运行的私有 ROS 图，替代 Docker 启动 fixture。"""

import asyncio

import pytest

from readonly_server import make_server


async def registered_tools():
    """取得只读服务上游函数的映射。"""
    server = await make_server()
    return {name: tool.fn for name, tool in (await server.get_tools()).items()}


@pytest.fixture(scope="session")
def tools():
    """提供上游测试拥有的同名 fixture，调用真实 WebSocket。"""
    return asyncio.run(registered_tools())
