# W30 P053 逐仓验收

提交 `619594221564e7928c830db85773aa407a047dcc`。 [上游仓库](https://github.com/SYSTRAN/faster-whisper)

案例环境为 CPU。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W30/P053/checkout.json) |
| 环境 | 通过 | [exit-code.txt](../../../runs/W30/P053/20261229T101820Z-env.wNve18/exit-code.txt) |
| 源码分析 | 通过 | [source.md](../../../projects/W30/P053/source.md) |
| 官方案例 | 通过 | [exit-code.txt](../../../runs/W30/P053/20261229T102212Z-official.cumkG7/exit-code.txt) · [argv.sh](../../../runs/W30/P053/20261229T102212Z-official.cumkG7/argv.sh) · [stdout.log](../../../runs/W30/P053/20261229T102212Z-official.cumkG7/stdout.log) · [inputs.sha256](../../../runs/W30/P053/20261229T102212Z-official.cumkG7/inputs.sha256) |
| 上游测试 | 通过 | [exit-code.txt](../../../runs/W30/P053/20261229T102330Z-upstream-test.qoTEl9/exit-code.txt) · [argv.sh](../../../runs/W30/P053/20261229T102330Z-upstream-test.qoTEl9/argv.sh) |
| 课程自动化 | 通过 | [exit-code.txt](../../../runs/W30/P053/20261229T102330Z-contract.T1Ke4T/exit-code.txt) · [argv.sh](../../../runs/W30/P053/20261229T102330Z-contract.T1Ke4T/argv.sh) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P053 CTranslate2 CPU int8 对同一 11 秒语音 WER 为 0%，该次实测 RTF 0.0244。上游模型索引测试通过。
