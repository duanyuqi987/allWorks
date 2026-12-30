# W40 P086 逐仓验收

提交 `59dc45d1027ff33546093a6448b28a53d719544b`。 [上游仓库](https://github.com/qdrant/qdrant)

案例环境为 本地服务。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W40/P086/checkout.json) |
| 环境 | 通过 | [exit-code.txt](../../../runs/W40/P086/20261230T020841Z-env.y4tL5D/exit-code.txt) · [argv.sh](../../../runs/W40/P086/20261230T020841Z-env.y4tL5D/argv.sh) · [binaries.sha256](../../../runs/W40/P086/20261230T020841Z-env.y4tL5D/binaries.sha256) |
| 源码分析 | 通过 | [source.md](../../../projects/W40/P086/source.md) |
| 官方案例 | 通过 | [exit-code.txt](../../../runs/W40/P086/20261230T023129Z-official.WnJQT7/exit-code.txt) · [argv.sh](../../../runs/W40/P086/20261230T023129Z-official.WnJQT7/argv.sh) · [metrics.json](../../../runs/W40/P086/20261230T023129Z-official.WnJQT7/metrics.json) |
| 上游测试 | 通过 | [exit-code.txt](../../../runs/W40/P086/20261230T023133Z-upstream-test.HdSDj5/exit-code.txt) · [argv.sh](../../../runs/W40/P086/20261230T023133Z-upstream-test.HdSDj5/argv.sh) · [stdout.log](../../../runs/W40/P086/20261230T023133Z-upstream-test.HdSDj5/stdout.log) |
| 课程自动化 | 通过 | [exit-code.txt](../../../runs/W40/P086/20261230T023159Z-contract.9SDIQp/exit-code.txt) · [argv.sh](../../../runs/W40/P086/20261230T023159Z-contract.9SDIQp/argv.sh) · [metrics.json](../../../runs/W40/P086/20261230T023159Z-contract.9SDIQp/metrics.json) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P086 真实向量查询与载荷过滤，错误维数 HTTP 400，上游 REST 脚本通过。
