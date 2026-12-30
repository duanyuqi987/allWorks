# P053 官方案例复现

CTranslate2 CPU int8 对同一 11 秒语音 WER 为 0%，该次实测 RTF 0.0244。上游模型索引测试通过。

使用公开 Systran tiny.en CTranslate2 固定版本权重和上游 README 的 WhisperModel.transcribe 接口，显式耗尽迭代器再计时。保留分段与真实 RTF。

[官方运行命令](../../../runs/W30/P053/20261229T102212Z-official.cumkG7/argv.sh) · [案例输出](../../../runs/W30/P053/20261229T102212Z-official.cumkG7/stdout.log) · [课程测试命令](../../../runs/W30/P053/20261229T102330Z-contract.T1Ke4T/argv.sh) · [部署证据](../../../runs/W30/P053/20261229T101820Z-env.wNve18/stdout.log) · [上游测试](../../../runs/W30/P053/20261229T102330Z-upstream-test.qoTEl9/stdout.log)
