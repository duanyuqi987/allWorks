# W36 P063 逐仓验收

提交 `b36689b4ca0001ddd77228e2247d77a47800eed3`。 [上游仓库](https://github.com/huggingface/speech-to-speech)

案例环境为 本地服务。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W36/P063/checkout.json) |
| 环境 | 通过 | [pip-freeze.txt](../../../runs/W36/P063/20261230T025407Z-env.YqGzFz/pip-freeze.txt) · [exit-code.txt](../../../runs/W36/P063/20261230T025407Z-env.YqGzFz/exit-code.txt) |
| 源码分析 | 通过 | [source.md](../../../projects/W36/P063/source.md) |
| 官方案例 | 通过 | [metrics.json](../../../runs/W36/P063/20261230T025233Z-official.KNmQR5/metrics.json) · [reply.wav](../../../runs/W36/P063/20261230T025233Z-official.KNmQR5/reply.wav) · [exit-code.txt](../../../runs/W36/P063/20261230T025233Z-official.KNmQR5/exit-code.txt) |
| 上游测试 | 通过 | [stdout.log](../../../runs/W36/P063/20261230T025415Z-upstream-test.9sZ0F5/stdout.log) · [exit-code.txt](../../../runs/W36/P063/20261230T025415Z-upstream-test.9sZ0F5/exit-code.txt) |
| 课程自动化 | 通过 | [metrics.json](../../../runs/W36/P063/20261230T025345Z-contract.oM5kN5/metrics.json) · [exit-code.txt](../../../runs/W36/P063/20261230T025345Z-contract.oM5kN5/exit-code.txt) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P063 纯 CPU 官方 Realtime 服务完成合成英语的检测、识别、真实 LLM 回复和 Kokoro 合成，返回 24 kHz。上游七组 203 项通过，课程问答及无效条目拒绝通过。
