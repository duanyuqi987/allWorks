# P051 官方案例复现

官方 Whisper tiny.en 识别 11 秒公共演讲，22 个参考词 WER 为 0% ，上游 9 项通过。

真实运行 Whisper CLI 与源提交中自带音频。CPU 下 FP32，FFmpeg 使用独立环境的二进制，官方模型文件比对发布 SHA-256。单个短语音样本只验证该路径。

[官方运行命令](../../../runs/W30/P051/20261229T101648Z-official.SpMIDE/argv.sh) · [案例输出](../../../runs/W30/P051/20261229T101648Z-official.SpMIDE/stdout.log) · [课程测试命令](../../../runs/W30/P051/20261229T101950Z-contract.zRiLug/argv.sh) · [部署证据](../../../runs/W30/P051/20261229T101412Z-env.bYX97r/stdout.log) · [上游测试](../../../runs/W30/P051/20261229T101648Z-upstream-test.M8fZcW/stdout.log)
