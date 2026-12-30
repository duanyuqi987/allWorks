# W35 P075 逐仓验收

提交 `d4f413da12265c0e65b8df4a88284594afc8841f`。 [上游仓库](https://github.com/livekit/agents)

案例环境为 本地服务。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W35/P075/checkout.json) |
| 环境 | 通过 | [exit-code.txt](../../../runs/W35/P075/20261230T014529Z-env.cCzIWN/exit-code.txt) · [argv.sh](../../../runs/W35/P075/20261230T014529Z-env.cCzIWN/argv.sh) · [pip-freeze.txt](../../../runs/W35/P075/20261230T014529Z-env.cCzIWN/pip-freeze.txt) |
| 源码分析 | 通过 | [source.md](../../../projects/W35/P075/source.md) |
| 官方案例 | 通过 | [exit-code.txt](../../../runs/W35/P075/20261230T014719Z-official.Gr5KUC/exit-code.txt) · [argv.sh](../../../runs/W35/P075/20261230T014719Z-official.Gr5KUC/argv.sh) · [metrics.json](../../../runs/W35/P075/20261230T014719Z-official.Gr5KUC/metrics.json) |
| 上游测试 | 通过 | [exit-code.txt](../../../runs/W35/P075/20261230T014529Z-upstream-test.JYhJE8/exit-code.txt) · [argv.sh](../../../runs/W35/P075/20261230T014529Z-upstream-test.JYhJE8/argv.sh) · [stdout.log](../../../runs/W35/P075/20261230T014529Z-upstream-test.JYhJE8/stdout.log) |
| 课程自动化 | 通过 | [exit-code.txt](../../../runs/W35/P075/20261230T014928Z-contract.txhWXU/exit-code.txt) · [argv.sh](../../../runs/W35/P075/20261230T014928Z-contract.txhWXU/argv.sh) · [metrics.json](../../../runs/W35/P075/20261230T014928Z-contract.txhWXU/metrics.json) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P075 本地回环 AgentSession 两轮回复可重复，上游会话边界测试 3 项通过。
