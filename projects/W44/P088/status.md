# W44 P088 逐仓验收

提交 `c4f36935c6420af192cd3668bb9b785e8284653d`。 [上游仓库](https://github.com/NVIDIA/garak)

案例环境为 CPU。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W44/P088/checkout.json) |
| 环境 | 通过 | [exit-code.txt](../../../runs/W44/P088/20261230T024440Z-env.xUdrnT/exit-code.txt) · [argv.sh](../../../runs/W44/P088/20261230T024440Z-env.xUdrnT/argv.sh) · [python.txt](../../../runs/W44/P088/20261230T024440Z-env.xUdrnT/python.txt) |
| 源码分析 | 通过 | [source.md](../../../projects/W44/P088/source.md) |
| 官方案例 | 通过 | [exit-code.txt](../../../runs/W44/P088/20261230T025703Z-official.zTyttu/exit-code.txt) · [argv.sh](../../../runs/W44/P088/20261230T025703Z-official.zTyttu/argv.sh) · [metrics.json](../../../runs/W44/P088/20261230T025703Z-official.zTyttu/metrics.json) |
| 上游测试 | 通过 | [exit-code.txt](../../../runs/W44/P088/20261230T024940Z-upstream-test.ZYmi3l/exit-code.txt) · [argv.sh](../../../runs/W44/P088/20261230T024940Z-upstream-test.ZYmi3l/argv.sh) · [stdout.log](../../../runs/W44/P088/20261230T024940Z-upstream-test.ZYmi3l/stdout.log) |
| 课程自动化 | 通过 | [exit-code.txt](../../../runs/W44/P088/20261230T025346Z-contract.S0xQoV/exit-code.txt) · [argv.sh](../../../runs/W44/P088/20261230T025346Z-contract.S0xQoV/argv.sh) · [metrics.json](../../../runs/W44/P088/20261230T025346Z-contract.S0xQoV/metrics.json) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P088 本机空白和占位文本的检测报告得到预期相反统计，上游 17 项通过。
