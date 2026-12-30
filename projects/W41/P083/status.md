# W41 P083 逐仓验收

提交 `847de5bcbb5371ed49cb460c3308b83f1a28ba8a`。 [上游仓库](https://github.com/topoteretes/cognee)

案例环境为 CPU。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W41/P083/checkout.json) |
| 环境 | 通过 | [exit-code.txt](../../../runs/W41/P083/20261230T025627Z-env.Cnr82a/exit-code.txt) · [argv.sh](../../../runs/W41/P083/20261230T025627Z-env.Cnr82a/argv.sh) · [pip-freeze.txt](../../../runs/W41/P083/20261230T025627Z-env.Cnr82a/pip-freeze.txt) |
| 源码分析 | 通过 | [source.md](../../../projects/W41/P083/source.md) |
| 官方案例 | 通过 | [exit-code.txt](../../../runs/W41/P083/20261230T025628Z-official.4nEHDR/exit-code.txt) · [argv.sh](../../../runs/W41/P083/20261230T025628Z-official.4nEHDR/argv.sh) · [metrics.json](../../../runs/W41/P083/20261230T025628Z-official.4nEHDR/metrics.json) |
| 上游测试 | 通过 | [exit-code.txt](../../../runs/W41/P083/20261230T025441Z-upstream-test.6UKHdr/exit-code.txt) · [argv.sh](../../../runs/W41/P083/20261230T025441Z-upstream-test.6UKHdr/argv.sh) · [stdout.log](../../../runs/W41/P083/20261230T025441Z-upstream-test.6UKHdr/stdout.log) |
| 课程自动化 | 通过 | [exit-code.txt](../../../runs/W41/P083/20261230T025817Z-contract.tPBHKk/exit-code.txt) · [argv.sh](../../../runs/W41/P083/20261230T025817Z-contract.tPBHKk/argv.sh) · [metrics.json](../../../runs/W41/P083/20261230T025817Z-contract.tPBHKk/metrics.json) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P083 官方代码图检索两个真实符号，独立 Mermaid 架构图导出通过，上游 24 项通过。
