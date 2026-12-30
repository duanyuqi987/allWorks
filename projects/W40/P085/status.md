# W40 P085 逐仓验收

提交 `11f3c7435e71024aa0a2b53710a28d3289d922d1`。 [上游仓库](https://github.com/chroma-core/chroma)

案例环境为 本地服务。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W40/P085/checkout.json) |
| 环境 | 通过 | [exit-code.txt](../../../runs/W40/P085/20261229T103559Z-env.RXSG2p/exit-code.txt) · [pip-freeze.txt](../../../runs/W40/P085/20261229T103559Z-env.RXSG2p/pip-freeze.txt) |
| 源码分析 | 通过 | [source.md](../../../projects/W40/P085/source.md) |
| 官方案例 | 通过 | [exit-code.txt](../../../runs/W40/P085/20261229T103600Z-official.Rqo6Si/exit-code.txt) · [argv.sh](../../../runs/W40/P085/20261229T103600Z-official.Rqo6Si/argv.sh) · [metrics.json](../../../runs/W40/P085/20261229T103600Z-official.Rqo6Si/metrics.json) |
| 上游测试 | 通过 | [exit-code.txt](../../../runs/W40/P085/20261229T103602Z-upstream-test.tu377i/exit-code.txt) · [argv.sh](../../../runs/W40/P085/20261229T103602Z-upstream-test.tu377i/argv.sh) · [stdout.log](../../../runs/W40/P085/20261229T103602Z-upstream-test.tu377i/stdout.log) |
| 课程自动化 | 通过 | [exit-code.txt](../../../runs/W40/P085/20261229T103603Z-contract.eCzNP4/exit-code.txt) · [argv.sh](../../../runs/W40/P085/20261229T103603Z-contract.eCzNP4/argv.sh) · [metrics.json](../../../runs/W40/P085/20261229T103603Z-contract.eCzNP4/metrics.json) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P085 稳定版 1.5.9 的持久化重开、最近邻排序、元数据筛选和空结果均通过。上游类型测试 2 项通过。
