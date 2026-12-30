# P050 官方案例复现

Silero VAD 在公开演讲的 11 秒样本上得到 5 段，1 秒全静音返回空。上游 22 项通过。

使用真实仓库自带 JIT 声音活动检测模型、官方 load_silero_vad、read_audio 和 get_speech_timestamps API。样本来自课程另一个上游已附的 JFK 公共演讲录音，人工端点真值尚未标记。

[官方运行命令](../../../runs/W29/P050/20261229T101735Z-official.zQT8m4/argv.sh) · [案例输出](../../../runs/W29/P050/20261229T101735Z-official.zQT8m4/stdout.log) · [课程测试命令](../../../runs/W29/P050/20261229T101735Z-official.zQT8m4/argv.sh) · [部署证据](../../../runs/W29/P050/20261229T101412Z-env.ykUwW7/stdout.log) · [上游测试](../../../runs/W29/P050/20261229T101648Z-upstream-test.Yx1rqE/stdout.log)
