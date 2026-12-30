# P051 源码学习记录

上游提交 86098128c0b4f24f0e2aa2994de830614b474227。

- FFmpeg 转单通道 16 kHz，再按解码所得 PCM 缩放为浮点。 [whisper/audio.py:25](https://github.com/openai/whisper/blob/86098128c0b4f24f0e2aa2994de830614b474227/whisper/audio.py#L25)

- 滑窗解码谱特征并给出转写语言、段文本及秒制边界。 [whisper/transcribe.py:38](https://github.com/openai/whisper/blob/86098128c0b4f24f0e2aa2994de830614b474227/whisper/transcribe.py#L38)

- 基础上游测试覆盖音频处理；课程还核对缺失文件的 FFmpeg 错误可观测。 [tests/test_audio.py:8](https://github.com/openai/whisper/blob/86098128c0b4f24f0e2aa2994de830614b474227/tests/test_audio.py#L8)
