# P050 源码学习记录

上游提交 446da2ad95fc90d67a3b12e12ea3f5410b9b3ec4。

- 模型入口加载仓库中捆绑的 JIT 或 ONNX 权重，推理前重置内部状态。 [src/silero_vad/model.py:6](https://github.com/snakers4/silero-vad/blob/446da2ad95fc90d67a3b12e12ea3f5410b9b3ec4/src/silero_vad/model.py#L6)

- 逐块概率经阈值、最短语音与静音间隙转换为边界。时间记录可选择样本数或秒。 [src/silero_vad/utils_vad.py:281](https://github.com/snakers4/silero-vad/blob/446da2ad95fc90d67a3b12e12ea3f5410b9b3ec4/src/silero_vad/utils_vad.py#L281)

- 全静音时没有候选，提取的音频保持空且 dtype 正确。 [tests/test_basic.py:25](https://github.com/snakers4/silero-vad/blob/446da2ad95fc90d67a3b12e12ea3f5410b9b3ec4/tests/test_basic.py#L25)
