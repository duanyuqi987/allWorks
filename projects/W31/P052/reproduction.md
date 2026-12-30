# P052 官方案例复现

whisper.cpp 官方 JFK 样例输出两段，22 个参考词 WER 为 0%，末段时间 10.76 秒。上游 3 项测试通过。

以相同工作站独立构建 C++/GGML CPU 版本，运行官方 whisper-cli 和示例 WAV，输出 JSON。加载模型使用上游发布的 GGML tiny.en。

[官方运行命令](../../../runs/W31/P052/20261229T101649Z-official.y2Ld2y/argv.sh) · [案例输出](../../../runs/W31/P052/20261229T101649Z-official.y2Ld2y/stdout.log) · [课程测试命令](../../../runs/W31/P052/20261229T101950Z-contract.uJtZcl/argv.sh) · [部署证据](../../../runs/W31/P052/20261229T101446Z-build.S7hIQJ/stdout.log) · [上游测试](../../../runs/W31/P052/20261229T101839Z-upstream-test.1o83wd/stdout.log)
