"""在本机向量存储验证 Mem0 写入和按用户读取的隔离。"""

import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import subprocess
import sys
from threading import Thread

from mem0 import Memory


class EmbeddingHandler(BaseHTTPRequestHandler):
    """为两个公开测试词提供固定向量的本机 OpenAI 兼容端点。"""

    def do_POST(self):
        """逐条返回固定十维向量及 OpenAI 客户端所需索引。"""
        if self.path != "/v1/embeddings":
            self.send_error(404)
            return
        request = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        data = []
        for index, phrase in enumerate(request["input"]):
            vector = [float("lidar" not in phrase), float("lidar" in phrase)] + [0.0] * 8
            data.append({"object": "embedding", "index": index, "embedding": vector})
        payload = json.dumps({"object": "list", "model": "course-fixture", "data": data}).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)


def build_memory(directory, embedding_url):
    """初始化带课程确定性嵌入器和持久目录的实际 Mem0。"""
    return Memory.from_config({
        "embedder": {"provider": "openai", "config": {
            "model": "course-fixture", "embedding_dims": 10, "api_key": "local-only",
            "openai_base_url": embedding_url,
        }},
        "llm": {"provider": "openai", "config": {"api_key": "local-only"}},
        "vector_store": {"provider": "qdrant", "config": {
            "path": str(directory / "vectors"), "collection_name": "allworks",
            "embedding_model_dims": 10,
        }},
        "history_db_path": str(directory / "history.sqlite"),
    })


def verify_user_isolation(memory):
    """写入两个账户的短文本，只检索当前账户并检查未知账户。"""
    memory.add("Use the camera fixture.", user_id="technician-a", infer=False)
    memory.add("Use the lidar fixture.", user_id="technician-b", infer=False)
    first = memory.search("fixture", filters={"user_id": "technician-a"})["results"]
    missing = memory.search("fixture", filters={"user_id": "unknown"})["results"]
    assert len(first) == 1 and "camera" in first[0]["memory"], first
    assert missing == [], missing
    return first[0]["id"], {"active_user_hits": len(first), "unknown_user_hits": len(missing)}


def verify_update_delete(memory, identity):
    """在真实存储中替换并删除指定用户的记忆。"""
    replacement = "Verify the camera mount."
    memory.update(identity, replacement)
    updated = memory.search("camera mount", filters={"user_id": "technician-a"})["results"]
    assert len(updated) == 1 and updated[0]["memory"] == replacement, updated
    memory.delete(identity)
    deleted = memory.search("camera mount", filters={"user_id": "technician-a"})["results"]
    assert deleted == [], deleted


def verify_disk_state(directory, url):
    """由全新解释器重新打开数据库，核对删除和保留记录。"""
    with build_memory(directory, url) as memory:
        removed = memory.search("camera", filters={"user_id": "technician-a"})["results"]
        retained = memory.search("lidar", filters={"user_id": "technician-b"})["results"]
        assert not removed and len(retained) == 1 and "lidar" in retained[0]["memory"]
        print(json.dumps({"deleted_after_restart": len(removed), "retained_after_restart": len(retained)}))


def run_lifecycle(directory, url, phase):
    """在当前进程验证写读删，再对已释放的存储启动读回。"""
    with build_memory(directory, url) as memory:
        identity, result = verify_user_isolation(memory)
        if phase == "contract":
            verify_update_delete(memory, identity)
            result["updated"] = True
        memory.vector_store.client.close()
    if phase == "contract":
        child = subprocess.run(
            [sys.executable, __file__, "readback", url], text=True, capture_output=True, timeout=25,
        )
        if child.returncode != 0:
            raise RuntimeError(child.stderr)
        result.update(json.loads(child.stdout.splitlines()[-1]))
    return result


def main():
    """在独立本机端口运行嵌入夹具，验证后关闭并记录结果。"""
    directory = Path(os.environ["EW_RUN_DIR"])
    phase = sys.argv[1]
    if phase == "readback":
        verify_disk_state(directory, sys.argv[2])
        return
    with ThreadingHTTPServer(("127.0.0.1", 0), EmbeddingHandler) as fixture:
        runner = Thread(target=fixture.serve_forever)
        runner.start()
        try:
            url = f"http://127.0.0.1:{fixture.server_port}/v1"
            output = json.dumps(run_lifecycle(directory, url, phase))
        finally:
            fixture.shutdown()
            runner.join()
    (directory / "metrics.json").write_text(output + "\n")
    print(output)


if __name__ == "__main__":
    main()
