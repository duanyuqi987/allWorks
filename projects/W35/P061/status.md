# W35 P061 逐仓验收

提交 `e6a55d2722a65870ef52a6c9f6ecfc0e90f38362`。 [上游仓库](https://github.com/kyutai-labs/moshi)

案例环境为 CPU。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W35/P061/checkout.json) |
| 环境 | 通过 | [exit-code.txt](../../../runs/W35/P061/20261230T014642Z-env.IeveYh/exit-code.txt) · [argv.sh](../../../runs/W35/P061/20261230T014642Z-env.IeveYh/argv.sh) · [python.txt](../../../runs/W35/P061/20261230T014642Z-env.IeveYh/python.txt) |
| 源码分析 | 通过 | [source.md](../../../projects/W35/P061/source.md) |
| 官方案例 | 通过 | [exit-code.txt](../../../runs/W35/P061/20261230T015634Z-official.z4GjH5/exit-code.txt) · [argv.sh](../../../runs/W35/P061/20261230T015634Z-official.z4GjH5/argv.sh) · [metrics.json](../../../runs/W35/P061/20261230T015634Z-official.z4GjH5/metrics.json) |
| 上游测试 | 通过 | [exit-code.txt](../../../runs/W35/P061/20261230T015317Z-upstream-test.5KS4pA/exit-code.txt) · [argv.sh](../../../runs/W35/P061/20261230T015317Z-upstream-test.5KS4pA/argv.sh) · [stdout.log](../../../runs/W35/P061/20261230T015317Z-upstream-test.5KS4pA/stdout.log) |
| 课程自动化 | 通过 | [exit-code.txt](../../../runs/W35/P061/20261230T015640Z-contract.V87sDP/exit-code.txt) · [argv.sh](../../../runs/W35/P061/20261230T015640Z-contract.V87sDP/argv.sh) · [metrics.json](../../../runs/W35/P061/20261230T015640Z-contract.V87sDP/metrics.json) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P061 Mimi 编码 55 帧，流式和批量解码均为 105600 个 24 kHz 样本，上游流式卷积 8 项通过。
