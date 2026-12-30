# W29 P049 逐仓验收

提交 `368c03716d1e92591906a84949bc477f3a834455`。 [上游仓库](https://github.com/dscripka/openWakeWord)

案例环境为 CPU。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W29/P049/checkout.json) |
| 环境 | 通过 | [exit-code.txt](../../../runs/W29/P049/20261230T013303Z-build.EgVAr3/exit-code.txt) · [argv.sh](../../../runs/W29/P049/20261230T013303Z-build.EgVAr3/argv.sh) · [pip-freeze.txt](../../../runs/W29/P049/20261230T013303Z-build.EgVAr3/pip-freeze.txt) |
| 源码分析 | 通过 | [source.md](../../../projects/W29/P049/source.md) |
| 官方案例 | 通过 | [exit-code.txt](../../../runs/W29/P049/20261230T013526Z-official.GhnmtU/exit-code.txt) · [argv.sh](../../../runs/W29/P049/20261230T013526Z-official.GhnmtU/argv.sh) · [metrics.json](../../../runs/W29/P049/20261230T013526Z-official.GhnmtU/metrics.json) |
| 上游测试 | 通过 | [exit-code.txt](../../../runs/W29/P049/20261230T013527Z-upstream-test.qN4zva/exit-code.txt) · [argv.sh](../../../runs/W29/P049/20261230T013527Z-upstream-test.qN4zva/argv.sh) · [stdout.log](../../../runs/W29/P049/20261230T013527Z-upstream-test.qN4zva/stdout.log) |
| 课程自动化 | 通过 | [exit-code.txt](../../../runs/W29/P049/20261230T013529Z-contract.M6hZRi/exit-code.txt) · [argv.sh](../../../runs/W29/P049/20261230T013529Z-contract.M6hZRi/argv.sh) · [metrics.json](../../../runs/W29/P049/20261230T013529Z-contract.M6hZRi/metrics.json) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P049 官方 Alexa WAV 唤醒峰值约 1.0，静音低于 0.000052，上游 2 项测试通过。
