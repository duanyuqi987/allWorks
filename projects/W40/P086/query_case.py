"""通过上游 REST 接口验证相似度、元数据筛选和维数约束。"""

import json
import os
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, urlopen


BASE = "http://127.0.0.1:16333"
COLLECTION = "/collections/workcell"


def request(method, endpoint, payload):
    """发送本机 JSON 查询并返回 Qdrant 的结果字段。"""
    encoded = json.dumps(payload).encode()
    with urlopen(Request(BASE + endpoint, data=encoded, method=method,
                         headers={"Content-Type": "application/json"}), timeout=45) as response:
        return json.load(response)["result"]


def populate():
    """创建全新集合并同步写入两条向量。"""
    request("PUT", COLLECTION, {"vectors": {"size": 2, "distance": "Dot"}})
    request("PUT", COLLECTION + "/points?wait=true", {"points": [
        {"id": 1, "vector": [1.0, 0.0], "payload": {"kind": "camera"}},
        {"id": 2, "vector": [0.0, 1.0], "payload": {"kind": "fixture"}},
    ]})


def query():
    """检查正常排序、指定类别和错误维数的返回。"""
    path = COLLECTION + "/points/query"
    plain = request("POST", path, {"query": [1.0, 0.0], "limit": 2})["points"]
    filtered = request("POST", path, {"query": [1.0, 0.0], "filter": {
        "must": [{"key": "kind", "match": {"value": "fixture"}}],
    }})["points"]
    assert [item["id"] for item in plain] == [1, 2]
    assert [item["id"] for item in filtered] == [2]
    try:
        request("POST", path, {"query": [1.0, 0.0, 0.0]})
    except HTTPError as error:
        assert error.code == 400, error
    else:
        raise AssertionError("query accepted a different embedding dimension")
    return {"nearest": [1, 2], "filtered": [2], "invalid_dimension_http": 400}


def main():
    """留存独立运行的实际断言。"""
    populate()
    output = json.dumps(query())
    (Path(os.environ["EW_RUN_DIR"]) / "metrics.json").write_text(output + "\n")
    print(output)


if __name__ == "__main__":
    main()
