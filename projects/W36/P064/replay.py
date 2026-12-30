"""启动本地回环协议夹具并检查官方 Reachy 对话应用的服务链路。"""

import asyncio
import json
import math
import os
import sys
import time
import urllib.request
from pathlib import Path

from websockets.asyncio.client import connect
from websockets.asyncio.server import serve


RUN = Path(os.environ["EW_RUN_DIR"])


def save(name, value):
    """仅保存可审计的协议与仿真数据。"""
    path = RUN / name
    pending = path.with_suffix(".pending")
    pending.write_text(json.dumps(value, indent=2) + "\n")
    pending.replace(path)


async def run_backend():
    """纯本地 WebSocket 夹具记录事件名，通过固定元数据确认响应。"""
    received = []

    async def fixture(socket):
        async for message in socket:
            event = json.loads(message)
            kind = event["type"]
            received.append(kind)
            save("backend-events.json", received)
            if kind == "response.create":
                response = {"id": "fixture-response", "object": "realtime.response", "output": []}
                for state, suffix in (("in_progress", "created"), ("completed", "done")):
                    response["status"] = state
                    await socket.send(json.dumps({"event_id": f"fixture-{suffix}", "type": f"response.{suffix}",
                                                  "response": response}))

    async with serve(fixture, "127.0.0.1", 8765):
        await asyncio.Future()


def run_app():
    """使用真实 SDK 的本地仿真机器人运行官方 --ui --no-camera 模式。"""
    from reachy_mini import ReachyMini
    from reachy_mini_conversation_app.main import parse_args, run

    sys.argv = ["reachy-mini-conversation-app", "--ui", "--no-camera"]
    args, _ = parse_args()
    robot = ReachyMini(connection_mode="localhost_only", media_backend="no_media")

    def paced_empty_audio():
        time.sleep(0.02)
        return None

    robot.media.get_audio_sample = paced_empty_audio
    run(args, robot=robot, instance_path=os.environ["REACHY_MINI_INSTANCE_PATH"])


async def rpc(socket, request_id, method, params):
    """接收待验证的普通 JSON-RPC 回复并略过服务器异步通知。"""
    await socket.send(json.dumps({"jsonrpc": "2.0", "id": request_id, "method": method, "params": params}))
    while True:
        data = json.loads(await asyncio.wait_for(socket.recv(), 4))
        if data.get("id") == request_id:
            return data


def http(path, *, port=8000):
    """从同一命名空间中的官方 HTTP 服务读取原始响应。"""
    with urllib.request.urlopen(f"http://127.0.0.1:{port}{path}", timeout=3) as result:
        return result.read()


async def wait_connected(socket):
    """等待页面报告 back-end WebSocket 已建立。"""
    for attempt in range(20):
        result = await rpc(socket, attempt + 1, "conversation.status", {})
        if result.get("result", {}).get("backend_connected"):
            return result["result"]
        await asyncio.sleep(0.3)
    raise RuntimeError(f"local backend remained disconnected: {result}")


async def verify(contract):
    """核对 MuJoCo、Web UI 会话和可选的无文本 RPC 拒绝行为。"""
    daemon = json.loads(http("/api/daemon/status"))
    assert daemon["simulation_enabled"] and daemon["no_media"] and daemon["state"] == "running"
    for _ in range(50):
        try:
            page = http("/", port=7860)
            if b"Reachy Mini" in page:
                break
        except OSError:
            pass
        await asyncio.sleep(0.3)
    else:
        raise RuntimeError("official app did not serve the settings UI")
    async with connect("ws://127.0.0.1:7860/rpc", open_timeout=4) as socket:
        status = await wait_connected(socket)
        if contract:
            malformed = await rpc(socket, 100, "conversation.say", {"text": ""})
            assert malformed["error"]["code"] == -32602
            assert (await rpc(socket, 101, "conversation.status", {}))["result"]["backend_connected"]
    for _ in range(25):
        event_file = RUN / "backend-events.json"
        if event_file.is_file():
            events = json.loads(event_file.read_text())
            if "session.update" in events and "response.create" in events:
                break
        await asyncio.sleep(0.25)
    else:
        raise RuntimeError("missing realtime handshake events")
    state = json.loads(http("/api/state/full?with_head_joints=true"))
    joint_positions = state["head_joints"]
    assert len(joint_positions) == 7 and all(math.isfinite(value) for value in joint_positions)
    metrics = {"daemon_version": daemon["version"], "mujoco": True, "hardware_id": daemon["hardware_id"],
               "media_disabled": daemon["no_media"], "head_joint_count": len(joint_positions),
               "ui_bytes": len(page), "backend_state": status["backend_connection_state"],
               "websocket_events": events, "invalid_rpc_rejected": contract}
    save("metrics.json", metrics)
    print(json.dumps(metrics))


if __name__ == "__main__":
    if "--backend" in sys.argv:
        asyncio.run(run_backend())
    elif "--app" in sys.argv:
        run_app()
    else:
        asyncio.run(verify("--contract" in sys.argv))
