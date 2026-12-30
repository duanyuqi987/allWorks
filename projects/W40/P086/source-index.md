# P086 上游源码索引

课程周次 W40。真实提交为 59dc45d1027ff33546093a6448b28a53d719544b，Git 树有 2947 条文件或子模块记录。

[固定提交](https://github.com/qdrant/qdrant/tree/59dc45d1027ff33546093a6448b28a53d719544b) · [课程阅读要求](../../../inputs/EmbodiedAI_95_Labs_48Weeks/weeks/W40/P086_qdrant/SOURCE_MAP.md)

以下入口来自该提交的文件树。调用链、可运行用例与测试结果见各项目验收记录。

## 课程提及路径

- [openapi/.gitignore](https://github.com/qdrant/qdrant/blob/59dc45d1027ff33546093a6448b28a53d719544b/openapi/.gitignore)
- [openapi/openapi-cluster.ytt.yaml](https://github.com/qdrant/qdrant/blob/59dc45d1027ff33546093a6448b28a53d719544b/openapi/openapi-cluster.ytt.yaml)
- [openapi/openapi-collections.ytt.yaml](https://github.com/qdrant/qdrant/blob/59dc45d1027ff33546093a6448b28a53d719544b/openapi/openapi-collections.ytt.yaml)
- [openapi/openapi-main.ytt.yaml](https://github.com/qdrant/qdrant/blob/59dc45d1027ff33546093a6448b28a53d719544b/openapi/openapi-main.ytt.yaml)
- [openapi/openapi-points.ytt.yaml](https://github.com/qdrant/qdrant/blob/59dc45d1027ff33546093a6448b28a53d719544b/openapi/openapi-points.ytt.yaml)
- [openapi/openapi-quotas.ytt.yaml](https://github.com/qdrant/qdrant/blob/59dc45d1027ff33546093a6448b28a53d719544b/openapi/openapi-quotas.ytt.yaml)
- [openapi/openapi-service.ytt.yaml](https://github.com/qdrant/qdrant/blob/59dc45d1027ff33546093a6448b28a53d719544b/openapi/openapi-service.ytt.yaml)
- [openapi/openapi-shard-snapshots.ytt.yaml](https://github.com/qdrant/qdrant/blob/59dc45d1027ff33546093a6448b28a53d719544b/openapi/openapi-shard-snapshots.ytt.yaml)
- [openapi/openapi-shards.ytt.yaml](https://github.com/qdrant/qdrant/blob/59dc45d1027ff33546093a6448b28a53d719544b/openapi/openapi-shards.ytt.yaml)
- [openapi/openapi-snapshots.ytt.yaml](https://github.com/qdrant/qdrant/blob/59dc45d1027ff33546093a6448b28a53d719544b/openapi/openapi-snapshots.ytt.yaml)
- [openapi/openapi.lib.yml](https://github.com/qdrant/qdrant/blob/59dc45d1027ff33546093a6448b28a53d719544b/openapi/openapi.lib.yml)
- [src/consensus.rs](https://github.com/qdrant/qdrant/blob/59dc45d1027ff33546093a6448b28a53d719544b/src/consensus.rs)

本类识别 1591 条。

## 依赖与许可证

- [Cargo.toml](https://github.com/qdrant/qdrant/blob/59dc45d1027ff33546093a6448b28a53d719544b/Cargo.toml)
- [Dockerfile](https://github.com/qdrant/qdrant/blob/59dc45d1027ff33546093a6448b28a53d719544b/Dockerfile)
- [LICENSE](https://github.com/qdrant/qdrant/blob/59dc45d1027ff33546093a6448b28a53d719544b/LICENSE)
- [README.md](https://github.com/qdrant/qdrant/blob/59dc45d1027ff33546093a6448b28a53d719544b/README.md)

本类识别 4 条。

## 官方示例线索

- [lib/wal/examples/bench.rs](https://github.com/qdrant/qdrant/blob/59dc45d1027ff33546093a6448b28a53d719544b/lib/wal/examples/bench.rs)
- [lib/wal/examples/wal.rs](https://github.com/qdrant/qdrant/blob/59dc45d1027ff33546093a6448b28a53d719544b/lib/wal/examples/wal.rs)
- [lib/edge/python/examples/__init__.py](https://github.com/qdrant/qdrant/blob/59dc45d1027ff33546093a6448b28a53d719544b/lib/edge/python/examples/__init__.py)
- [lib/edge/python/examples/add-named-vector.py](https://github.com/qdrant/qdrant/blob/59dc45d1027ff33546093a6448b28a53d719544b/lib/edge/python/examples/add-named-vector.py)
- [lib/edge/python/examples/bm25-search.py](https://github.com/qdrant/qdrant/blob/59dc45d1027ff33546093a6448b28a53d719544b/lib/edge/python/examples/bm25-search.py)
- [lib/edge/python/examples/common.py](https://github.com/qdrant/qdrant/blob/59dc45d1027ff33546093a6448b28a53d719544b/lib/edge/python/examples/common.py)
- [lib/edge/python/examples/demo.py](https://github.com/qdrant/qdrant/blob/59dc45d1027ff33546093a6448b28a53d719544b/lib/edge/python/examples/demo.py)
- [lib/edge/python/examples/fusion-query.py](https://github.com/qdrant/qdrant/blob/59dc45d1027ff33546093a6448b28a53d719544b/lib/edge/python/examples/fusion-query.py)
- [lib/edge/python/examples/hybrid_search_dbsf.py](https://github.com/qdrant/qdrant/blob/59dc45d1027ff33546093a6448b28a53d719544b/lib/edge/python/examples/hybrid_search_dbsf.py)
- [lib/edge/python/examples/load-existing.py](https://github.com/qdrant/qdrant/blob/59dc45d1027ff33546093a6448b28a53d719544b/lib/edge/python/examples/load-existing.py)
- [lib/edge/python/examples/mmr-query.py](https://github.com/qdrant/qdrant/blob/59dc45d1027ff33546093a6448b28a53d719544b/lib/edge/python/examples/mmr-query.py)
- [lib/edge/python/examples/multivector-colbert.py](https://github.com/qdrant/qdrant/blob/59dc45d1027ff33546093a6448b28a53d719544b/lib/edge/python/examples/multivector-colbert.py)

本类识别 31 条。

## 测试与持续集成线索

- [tests/basic_api_test.sh](https://github.com/qdrant/qdrant/blob/59dc45d1027ff33546093a6448b28a53d719544b/tests/basic_api_test.sh)
- [tests/basic_grpc_inference_test.sh](https://github.com/qdrant/qdrant/blob/59dc45d1027ff33546093a6448b28a53d719544b/tests/basic_grpc_inference_test.sh)
- [tests/basic_grpc_test.sh](https://github.com/qdrant/qdrant/blob/59dc45d1027ff33546093a6448b28a53d719544b/tests/basic_grpc_test.sh)
- [tests/basic_multivector_grpc_test.sh](https://github.com/qdrant/qdrant/blob/59dc45d1027ff33546093a6448b28a53d719544b/tests/basic_multivector_grpc_test.sh)
- [tests/basic_query_grpc_test.sh](https://github.com/qdrant/qdrant/blob/59dc45d1027ff33546093a6448b28a53d719544b/tests/basic_query_grpc_test.sh)
- [tests/basic_sparse_grpc_test.sh](https://github.com/qdrant/qdrant/blob/59dc45d1027ff33546093a6448b28a53d719544b/tests/basic_sparse_grpc_test.sh)
- [tests/basic_sparse_test.sh](https://github.com/qdrant/qdrant/blob/59dc45d1027ff33546093a6448b28a53d719544b/tests/basic_sparse_test.sh)
- [tests/grpc_consistency_check.sh](https://github.com/qdrant/qdrant/blob/59dc45d1027ff33546093a6448b28a53d719544b/tests/grpc_consistency_check.sh)
- [tests/integration-tests-api-key.sh](https://github.com/qdrant/qdrant/blob/59dc45d1027ff33546093a6448b28a53d719544b/tests/integration-tests-api-key.sh)
- [tests/integration-tests.sh](https://github.com/qdrant/qdrant/blob/59dc45d1027ff33546093a6448b28a53d719544b/tests/integration-tests.sh)
- [tests/openapi_consistency_check.sh](https://github.com/qdrant/qdrant/blob/59dc45d1027ff33546093a6448b28a53d719544b/tests/openapi_consistency_check.sh)
- [tests/per_collection_metrics_test.sh](https://github.com/qdrant/qdrant/blob/59dc45d1027ff33546093a6448b28a53d719544b/tests/per_collection_metrics_test.sh)

本类识别 589 条。
