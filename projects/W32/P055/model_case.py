"""通过官方 Ollama 聊天接口验证 GGUF 导入、流结束和超时。"""

import json
from pathlib import Path
import sys
from urllib.error import HTTPError
from urllib.request import Request, urlopen


BASE = "http://127.0.0.1:18155"


def request_for(model, stream):
    """构造仅面向当前回环服务的官方聊天请求。"""
    payload = json.dumps({
        "model": model, "messages": [{"role": "user", "content": "What is 2 + 5? Reply with only the number."}],
        "stream": stream, "think": False,
        "options": {"temperature": 0, "num_predict": 32, "seed": 1407},
    }).encode()
    return Request(BASE + "/api/chat", data=payload, headers={"Content-Type": "application/json"})


def verify_chat_stream():
    """按 NDJSON 帧还原聊天内容并检查唯一结束帧。"""
    with urlopen(request_for("workcell", stream=True), timeout=100) as response:
        frames = [json.loads(line) for line in response if line.strip()]
    answer = "".join(frame["message"]["content"] for frame in frames).strip()
    assert answer == "7", frames
    assert [frame["done"] for frame in frames] == [False] * (len(frames) - 1) + [True], frames
    assert frames[-1]["eval_count"] > 0 and len(frames) >= 2, frames
    return {"response": answer, "frames": len(frames), "tokens": frames[-1]["eval_count"], "done": True}


def verify_missing_model():
    """记录未知模型的真实 HTTP 状态。"""
    try:
        with urlopen(request_for("missing-model", stream=False), timeout=8) as response:
            response.read()
    except HTTPError as error:
        assert error.code == 404, error
        return error.code
    raise AssertionError("missing model returned a successful response")


def verify_client_deadline():
    """对首次 CPU 加载设置毫秒级读取时限，确认客户端能中止。"""
    try:
        with urlopen(request_for("workcell", stream=False), timeout=0.01) as response:
            response.read()
    except TimeoutError:
        return True
    raise AssertionError("an uninitialized runner unexpectedly met the 10 ms deadline")


def model_digest():
    """从实际导入清单读取模型摘要。"""
    with urlopen(BASE + "/api/tags", timeout=5) as response:
        models = json.load(response)["models"]
    installed, = models
    assert len(installed["digest"]) == 64
    return installed["digest"]


def main():
    """保留真实的分帧响应、模型摘要与错误对照。"""
    contract = sys.argv[1] == "contract"
    timeout_reproduced = verify_client_deadline() if contract else None
    result = verify_chat_stream()
    result["model_digest"] = model_digest()
    result["context"] = 1024
    if contract:
        result["missing_model_http"] = verify_missing_model()
        result["read_timeout_10ms"] = timeout_reproduced
    output = json.dumps(result, ensure_ascii=False)
    Path("metrics.json").write_text(output + "\n")
    print(output)


if __name__ == "__main__":
    main()
