# W30 P051 逐仓验收

提交 `86098128c0b4f24f0e2aa2994de830614b474227`。 [上游仓库](https://github.com/openai/whisper)

案例环境为 CPU。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W30/P051/checkout.json) |
| 环境 | 通过 | [exit-code.txt](../../../runs/W30/P051/20261229T101412Z-env.bYX97r/exit-code.txt) |
| 源码分析 | 通过 | [source.md](../../../projects/W30/P051/source.md) |
| 官方案例 | 通过 | [exit-code.txt](../../../runs/W30/P051/20261229T101648Z-official.SpMIDE/exit-code.txt) · [argv.sh](../../../runs/W30/P051/20261229T101648Z-official.SpMIDE/argv.sh) · [stdout.log](../../../runs/W30/P051/20261229T101648Z-official.SpMIDE/stdout.log) · [inputs.sha256](../../../runs/W30/P051/20261229T101648Z-official.SpMIDE/inputs.sha256) |
| 上游测试 | 通过 | [exit-code.txt](../../../runs/W30/P051/20261229T101648Z-upstream-test.M8fZcW/exit-code.txt) · [argv.sh](../../../runs/W30/P051/20261229T101648Z-upstream-test.M8fZcW/argv.sh) |
| 课程自动化 | 通过 | [exit-code.txt](../../../runs/W30/P051/20261229T101950Z-contract.zRiLug/exit-code.txt) · [argv.sh](../../../runs/W30/P051/20261229T101950Z-contract.zRiLug/argv.sh) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P051 官方 Whisper tiny.en 识别 11 秒公共演讲，22 个参考词 WER 为 0% ，上游 9 项通过。
