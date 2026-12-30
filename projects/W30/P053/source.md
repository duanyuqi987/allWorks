# P053 源码学习记录

上游提交 619594221564e7928c830db85773aa407a047dcc。

- 模型封装接收设备和量化精度，解码 API 用生成器惰性产出段。 [faster_whisper/transcribe.py:620](https://github.com/SYSTRAN/faster-whisper/blob/619594221564e7928c830db85773aa407a047dcc/faster_whisper/transcribe.py#L620)

- PyAV 解码并重采样到模型约定的单声道采样率。 [faster_whisper/audio.py:25](https://github.com/SYSTRAN/faster-whisper/blob/619594221564e7928c830db85773aa407a047dcc/faster_whisper/audio.py#L25)

- 检查支持的模型标识清单；真实识别准确度通过独立 22 词对照测试。 [tests/test_utils.py:6](https://github.com/SYSTRAN/faster-whisper/blob/619594221564e7928c830db85773aa407a047dcc/tests/test_utils.py#L6)
