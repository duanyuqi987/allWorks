"""运行真实 E2B SDK 请求，对照本地 API 生命周期夹具。"""

from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import os
from pathlib import Path
from threading import Thread

from e2b import Sandbox


class LifecycleHandler(BaseHTTPRequestHandler):
    """响应本地创建和删除 HTTP 请求，不分配外部沙箱。"""

    def do_POST(self):
        """核对平台模板名，并返回符合 SDK 模型的沙箱描述。"""
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        assert self.path == "/v2/sandboxes" and body["templateID"] == "base"
        self.server.events.append(["create", body["templateID"]])
        payload = json.dumps({
            "templateID": "base", "sandboxID": "allworks-example", "clientID": "local",
            "envdVersion": "0.3.0", "domain": "127.0.0.1",
        }).encode()
        self.send_response(201)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)

    def do_DELETE(self):
        """核对删除地址并把观察的调用顺序留作证据。"""
        assert self.path == "/sandboxes/allworks-example"
        self.server.events.append(["delete", self.path])
        self.send_response(204)
        self.end_headers()


def main():
    """让 SDK 消费实际序列化的请求和响应，并检查生命周期。"""
    with ThreadingHTTPServer(("127.0.0.1", 0), LifecycleHandler) as fixture:
        fixture.events = []
        runner = Thread(target=fixture.serve_forever)
        runner.start()
        try:
            instance = Sandbox.create(
                "base", api_key="e2b_" + "0" * 40,
                api_url=f"http://127.0.0.1:{fixture.server_port}", request_timeout=3,
            )
            assert instance.sandbox_id == "allworks-example"
            assert instance.kill()
            assert [event[0] for event in fixture.events] == ["create", "delete"]
            output = json.dumps({"mock_control_plane": True, "events": fixture.events})
        finally:
            fixture.shutdown()
            runner.join()
    (Path(os.environ["EW_RUN_DIR"]) / "metrics.json").write_text(output + "\n")
    print(output)


if __name__ == "__main__":
    main()
