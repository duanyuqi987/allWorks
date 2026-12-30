#!/usr/bin/python3
"""对本地 MCP 进程完成协议握手和只读接口检查。"""

import argparse
import json
import os
from pathlib import Path
import selectors
import subprocess
from time import monotonic


class Session:
    """使用按行传输的 JSON-RPC 与课程进程通信。"""

    def __init__(self, process):
        self.process = process
        self.selector = selectors.DefaultSelector()
        self.selector.register(process.stdout, selectors.EVENT_READ)
        self.pending = b""
        self.request_id = 0

    def send(self, method, params, request=True):
        """发送单个协议消息并选择是否等待关联回复。"""
        message = {"jsonrpc": "2.0", "method": method, "params": params}
        if request:
            self.request_id += 1
            message["id"] = self.request_id
        self.process.stdin.write((json.dumps(message) + "\n").encode())
        self.process.stdin.flush()
        if request:
            return self.response()

    def response(self):
        """读取当前请求的结果，跳过其它通知。"""
        deadline = monotonic() + 15
        while monotonic() < deadline:
            if b"\n" not in self.pending:
                if not self.selector.select(max(deadline - monotonic(), 0)):
                    break
                incoming = os.read(self.process.stdout.fileno(), 65536)
                if not incoming:
                    raise RuntimeError("MCP process closed its output")
                self.pending += incoming
            if b"\n" in self.pending:
                line, self.pending = self.pending.split(b"\n", 1)
                answer = json.loads(line)
                if answer.get("id") == self.request_id:
                    if "error" in answer:
                        raise RuntimeError(answer["error"])
                    return answer["result"]
        raise TimeoutError("MCP response deadline reached")


def check_tools(process, args):
    """核对初始化返回的版本和声明的工具，按需观察一个测试调用。"""
    server = Session(process)
    initialized = server.send("initialize", {
        "protocolVersion": "2025-03-26", "capabilities": {},
        "clientInfo": {"name": "allworks-course", "version": "1.0"},
    })
    server.send("notifications/initialized", {}, request=False)
    tools = sorted(item["name"] for item in server.send("tools/list", {})["tools"])
    assert all(name in tools for name in args.required), (args.required, tools)
    assert not any(name in tools for name in args.forbidden), (args.forbidden, tools)
    record = {"server": initialized["serverInfo"]["name"],
              "protocol": initialized["protocolVersion"], "tools": tools}
    if args.call:
        assert args.call in args.required
        record["local_tool_result"] = server.send("tools/call", {
            "name": args.call, "arguments": json.loads(args.arguments),
        })
    return record


def main():
    """记录确认的只读协议能力，不向外部发布运行数据。"""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--required", action="append", default=[])
    parser.add_argument("--forbidden", action="append", default=[])
    parser.add_argument("--call")
    parser.add_argument("--arguments", default="{}")
    parser.add_argument("server", nargs=argparse.REMAINDER)
    args = parser.parse_args()
    command = args.server[1:] if args.server[:1] == ["--"] else args.server
    if not command:
        parser.error("local MCP server command required")
    with subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.PIPE) as child:
        try:
            record = check_tools(child, args)
        finally:
            child.terminate()
            try:
                child.wait(timeout=5)
            except subprocess.TimeoutExpired:
                child.kill()
                child.wait(timeout=5)
    output = json.dumps(record, ensure_ascii=False)
    (Path(os.environ["EW_RUN_DIR"]) / "metrics.json").write_text(output + "\n")
    print(output)
    if args.call and record["local_tool_result"].get("isError"):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
