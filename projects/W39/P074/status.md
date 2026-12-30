# W39 P074 逐仓验收

提交 `5cf92330404ea5860077b488557bdce2268e980e`。 [上游仓库](https://github.com/PaddlePaddle/PaddleOCR)

案例环境为 CPU。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W39/P074/checkout.json) |
| 环境 | 通过 | [exit-code.txt](../../../runs/W39/P074/20261230T022610Z-env.witv99/exit-code.txt) · [pip-freeze.txt](../../../runs/W39/P074/20261230T022610Z-env.witv99/pip-freeze.txt) · [release-ref.tsv](../../../runs/W39/P074/20261230T022610Z-env.witv99/release-ref.tsv) · [wheels.sha256](../../../runs/W39/P074/20261230T022610Z-env.witv99/wheels.sha256) · [exit-code.txt](../../../runs/W39/P074/20261230T022853Z-env.7Omftc/exit-code.txt) · [stdout.log](../../../runs/W39/P074/20261230T022853Z-env.7Omftc/stdout.log) |
| 源码分析 | 通过 | [source.md](../../../projects/W39/P074/source.md) |
| 官方案例 | 通过 | [exit-code.txt](../../../runs/W39/P074/20261230T022624Z-official.z3EV44/exit-code.txt) · [metrics.json](../../../runs/W39/P074/20261230T022624Z-official.z3EV44/metrics.json) · [inputs.sha256](../../../runs/W39/P074/20261230T022624Z-official.z3EV44/inputs.sha256) |
| 上游测试 | 通过 | [exit-code.txt](../../../runs/W39/P074/20261230T022630Z-upstream-test.UadwAZ/exit-code.txt) · [stdout.log](../../../runs/W39/P074/20261230T022630Z-upstream-test.UadwAZ/stdout.log) |
| 课程自动化 | 通过 | [exit-code.txt](../../../runs/W39/P074/20261230T022633Z-contract.OnhA9y/exit-code.txt) · [metrics.json](../../../runs/W39/P074/20261230T022633Z-contract.OnhA9y/metrics.json) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P074 PP-OCRv6 tiny 在官方图像上识别 33 个区域，验收 4 个通用字段，空白图 0 个。上游 15 项字符断言通过。
