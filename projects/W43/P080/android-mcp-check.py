#!/usr/bin/python3
"""用真实 MCP 进程操作隔离 Android 模拟器的本地课程夹具。"""

from base64 import b64decode
from hashlib import sha256
import json
import os
from pathlib import Path
from runpy import run_path
from struct import unpack
import subprocess
import sys
import time


DEVICE = "emulator-5554"
PACKAGE = "org.allworks.course.counter"


def call(session, name, **arguments):
    """调用插件工具并保留明确错误语义。"""
    result = session.send("tools/call", {"name": name, "arguments": arguments})
    if result.get("isError"):
        raise RuntimeError(f"{name} failed: {result.get('content')}")
    return result["content"]


def text_value(content):
    """提取上游 MCP 返回的文本块。"""
    return "\n".join(block["text"] for block in content if block.get("type") == "text")


def elements(session, expected):
    """等待指定状态出现并解析实际 UI 节点和屏幕边界。"""
    for _ in range(4):
        response = call(session, "mobile_list_elements_on_screen", device=DEVICE, format="json")
        value = text_value(response)
        items = json.loads(value.removeprefix("Found these elements on screen: "))
        if any(node.get("text") == expected for node in items):
            return items
        time.sleep(0.3)
    raise AssertionError(f"emulator counter did not reach {expected}")


def screenshot(session, path):
    """保存 MCP 的真实屏幕 PNG 并核对尺寸和摘要。"""
    reply = call(session, "mobile_take_screenshot", device=DEVICE)
    block = next(item for item in reply if item.get("type") == "image")
    raw = b64decode(block["data"], validate=True)
    assert block["mimeType"] == "image/png" and raw.startswith(b"\x89PNG\r\n\x1a\n")
    width, height = unpack(">II", raw[16:24])
    assert width > 0 and height > 0
    path.write_bytes(raw)
    return {"size": [width, height], "sha256": sha256(raw).hexdigest(), "bytes": len(raw)}


def exercise(session, run):
    """点击按钮，验证状态从 0 变为 1 并拒绝无效的点击参数。"""
    assert DEVICE in text_value(call(session, "mobile_list_available_devices"))
    call(session, "mobile_launch_app", device=DEVICE, packageName=PACKAGE)
    initial = elements(session, "Course count 0")
    button = next(node for node in initial if (node.get("text") or "").lower() == "increase count")
    coords = button["coordinates"]
    assert coords["width"] > 0 and coords["height"] > 0
    x, y = (coords[a] + coords[b] // 2 for a, b in (("x", "width"), ("y", "height")))
    before = screenshot(session, run / "before.png")
    call(session, "mobile_click_on_screen_at_coordinates", device=DEVICE, x=x, y=y)
    elements(session, "Course count 1")
    after = screenshot(session, run / "after.png")
    assert before["size"] == after["size"] and before["sha256"] != after["sha256"]
    reply = session.send("tools/call", {"name": "mobile_click_on_screen_at_coordinates",
                                        "arguments": {"device": DEVICE}})
    assert reply.get("isError"), reply
    elements(session, "Course count 1")
    return {"device": DEVICE, "package": PACKAGE, "count_before": 0, "count_after": 1,
            "click": [x, y], "before": before, "after": after, "invalid_click_rejected": True}


def main():
    """复用课程 JSON-RPC 运行器，使调用和截图存入相同证据目录。"""
    root = Path(os.environ["EW_ROOT"])
    run = Path(os.environ["EW_RUN_DIR"])
    session_type = run_path(str(root / "tools/probe-mcp-stdio.py"))["Session"]
    with subprocess.Popen(["node", sys.argv[1]], stdin=subprocess.PIPE, stdout=subprocess.PIPE) as child:
        try:
            session = session_type(child)
            session.send("initialize", {"protocolVersion": "2025-03-26", "capabilities": {},
                                        "clientInfo": {"name": "allworks-android", "version": "1"}})
            session.send("notifications/initialized", {}, request=False)
            result = exercise(session, run)
        finally:
            child.terminate()
            child.wait(timeout=6)
    output = json.dumps(result, ensure_ascii=False)
    (run / "metrics.json").write_text(output + "\n")
    print(output)


if __name__ == "__main__":
    main()
