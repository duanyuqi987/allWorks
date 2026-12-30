# P086 Qdrant 源码导读

固定提交 `59dc45d1027ff33546093a6448b28a53d719544b` 是 `v1.21.0` 标签指向的提交。服务二进制从同版本官方 OCI 镜像提取，镜像摘要在环境日志中。

| 文件 | 调用链 |
| --- | --- |
| [upsert_points](../../../upstream/W40/P086/src/actix/api/update_api.rs#L34) | REST 解码向量和载荷，将写入请求提交给集合分发层，`wait=true` 等待更新确认。 |
| [query_points](../../../upstream/W40/P086/src/actix/api/query_api.rs#L34) | 处理查询、距离排序与过滤条件，组装带分数的结果。 |
| [默认配置](../../../upstream/W40/P086/config/config.yaml#L212) | 没有指定分段数时根据可用 CPU 估算，服务并发数可通过配置限制。 |
| [上游 REST 回归](../../../upstream/W40/P086/tests/basic_api_test.sh) | 描述了向量集合的创建、索引、写入、读取与搜索。 |

这条链路里，向量相似度和载荷过滤在同一集合的查询中生效。集合固定向量维数，错误维数从查询入口返回。
