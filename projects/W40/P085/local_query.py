"""使用 Chroma 官方 Collection API 检查本地持久化、筛选与空结果。"""

import json
import os
from pathlib import Path
import unittest

import chromadb
from chromadb.config import Settings


RUN = Path(os.environ["EW_RUN_DIR"])


def collection():
    """只使用本地数据卷和指定的合成嵌入。"""
    client = chromadb.PersistentClient(path=str(RUN / "database"),
                                       settings=Settings(anonymized_telemetry=False))
    return client.get_or_create_collection("course_workcell", embedding_function=None)


class QueryTests(unittest.TestCase):
    """断言过滤不会放宽条件，并保留离线重开后的结果。"""

    def test_insert_query_and_empty_filter(self):
        """以官方 add/query 接口保存三条向量，再验证空集合的返回结构。"""
        store = collection()
        store.upsert(ids=["camera", "speech", "fixture"],
                     embeddings=[[1.0, 0.0], [0.0, 1.0], [0.8, 0.2]],
                     documents=["camera observation", "speech event", "fixture"],
                     metadatas=[{"kind": "vision"}, {"kind": "speech"}, {"kind": "synthetic"}])
        nearest = collection().query(query_embeddings=[[1.0, 0.0]], n_results=2)
        filtered = collection().query(query_embeddings=[[1.0, 0.0]], n_results=1,
                                      where={"kind": "speech"})
        empty = collection().query(query_embeddings=[[1.0, 0.0]], n_results=2,
                                   where={"kind": "absent"})
        self.assertEqual(nearest["ids"], [["camera", "fixture"]])
        self.assertEqual(filtered["ids"], [["speech"]])
        self.assertEqual(empty["ids"], [[]])
        self.assertEqual(empty["documents"], [[]])
        metrics = {"version": chromadb.__version__, "nearest": nearest["ids"],
                   "filtered": filtered["ids"], "empty": empty["ids"]}
        (RUN / "metrics.json").write_text(json.dumps(metrics, indent=2) + "\n")
        print(json.dumps(metrics))


if __name__ == "__main__":
    unittest.main(verbosity=2)
