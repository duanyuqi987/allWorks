# P058 上游源码索引

课程周次 W33。真实提交为 30dbae43de808be99772ec9b5563dde1b3cec483，Git 树有 197 条文件或子模块记录。

[固定提交](https://github.com/OHF-Voice/piper1-gpl/tree/30dbae43de808be99772ec9b5563dde1b3cec483) · [课程阅读要求](../../../inputs/EmbodiedAI_95_Labs_48Weeks/weeks/W33/P058_piper1-gpl/SOURCE_MAP.md)

以下入口来自该提交的文件树。调用链、可运行用例与测试结果见各项目验收记录。

## 课程提及路径

- [docs/API_PYTHON.md](https://github.com/OHF-Voice/piper1-gpl/blob/30dbae43de808be99772ec9b5563dde1b3cec483/docs/API_PYTHON.md)
- [docs/CLI.md](https://github.com/OHF-Voice/piper1-gpl/blob/30dbae43de808be99772ec9b5563dde1b3cec483/docs/CLI.md)
- [src/piper/__init__.py](https://github.com/OHF-Voice/piper1-gpl/blob/30dbae43de808be99772ec9b5563dde1b3cec483/src/piper/__init__.py)
- [src/piper_tts/__init__.py](https://github.com/OHF-Voice/piper1-gpl/blob/30dbae43de808be99772ec9b5563dde1b3cec483/src/piper_tts/__init__.py)
- [src/piper_tts/__main__.py](https://github.com/OHF-Voice/piper1-gpl/blob/30dbae43de808be99772ec9b5563dde1b3cec483/src/piper_tts/__main__.py)
- [src/piper_tts/audio_playback.py](https://github.com/OHF-Voice/piper1-gpl/blob/30dbae43de808be99772ec9b5563dde1b3cec483/src/piper_tts/audio_playback.py)
- [src/piper_tts/config.py](https://github.com/OHF-Voice/piper1-gpl/blob/30dbae43de808be99772ec9b5563dde1b3cec483/src/piper_tts/config.py)
- [src/piper_tts/const.py](https://github.com/OHF-Voice/piper1-gpl/blob/30dbae43de808be99772ec9b5563dde1b3cec483/src/piper_tts/const.py)
- [src/piper_tts/download_voices.py](https://github.com/OHF-Voice/piper1-gpl/blob/30dbae43de808be99772ec9b5563dde1b3cec483/src/piper_tts/download_voices.py)
- [src/piper_tts/espeakbridge.c](https://github.com/OHF-Voice/piper1-gpl/blob/30dbae43de808be99772ec9b5563dde1b3cec483/src/piper_tts/espeakbridge.c)
- [src/piper_tts/espeakbridge.pyi](https://github.com/OHF-Voice/piper1-gpl/blob/30dbae43de808be99772ec9b5563dde1b3cec483/src/piper_tts/espeakbridge.pyi)
- [src/piper_tts/g2pw_onnx.py](https://github.com/OHF-Voice/piper1-gpl/blob/30dbae43de808be99772ec9b5563dde1b3cec483/src/piper_tts/g2pw_onnx.py)

本类识别 74 条。

## 依赖与许可证

- [CMakeLists.txt](https://github.com/OHF-Voice/piper1-gpl/blob/30dbae43de808be99772ec9b5563dde1b3cec483/CMakeLists.txt)
- [COPYING](https://github.com/OHF-Voice/piper1-gpl/blob/30dbae43de808be99772ec9b5563dde1b3cec483/COPYING)
- [Dockerfile](https://github.com/OHF-Voice/piper1-gpl/blob/30dbae43de808be99772ec9b5563dde1b3cec483/Dockerfile)
- [pyproject.toml](https://github.com/OHF-Voice/piper1-gpl/blob/30dbae43de808be99772ec9b5563dde1b3cec483/pyproject.toml)
- [README.md](https://github.com/OHF-Voice/piper1-gpl/blob/30dbae43de808be99772ec9b5563dde1b3cec483/README.md)
- [setup.py](https://github.com/OHF-Voice/piper1-gpl/blob/30dbae43de808be99772ec9b5563dde1b3cec483/setup.py)

本类识别 6 条。

## 官方示例线索

此索引未识别到匹配文件。

## 测试与持续集成线索

- [tests/__init__.py](https://github.com/OHF-Voice/piper1-gpl/blob/30dbae43de808be99772ec9b5563dde1b3cec483/tests/__init__.py)
- [tests/generate_test_voice.py](https://github.com/OHF-Voice/piper1-gpl/blob/30dbae43de808be99772ec9b5563dde1b3cec483/tests/generate_test_voice.py)
- [tests/test_audio_playback.py](https://github.com/OHF-Voice/piper1-gpl/blob/30dbae43de808be99772ec9b5563dde1b3cec483/tests/test_audio_playback.py)
- [tests/test_chinese_celsius.py](https://github.com/OHF-Voice/piper1-gpl/blob/30dbae43de808be99772ec9b5563dde1b3cec483/tests/test_chinese_celsius.py)
- [tests/test_chinese_phonemizer.py](https://github.com/OHF-Voice/piper1-gpl/blob/30dbae43de808be99772ec9b5563dde1b3cec483/tests/test_chinese_phonemizer.py)
- [tests/test_chinese_unicode_minus.py](https://github.com/OHF-Voice/piper1-gpl/blob/30dbae43de808be99772ec9b5563dde1b3cec483/tests/test_chinese_unicode_minus.py)
- [tests/test_cli.py](https://github.com/OHF-Voice/piper1-gpl/blob/30dbae43de808be99772ec9b5563dde1b3cec483/tests/test_cli.py)
- [tests/test_data_dir.py](https://github.com/OHF-Voice/piper1-gpl/blob/30dbae43de808be99772ec9b5563dde1b3cec483/tests/test_data_dir.py)
- [tests/test_download_voices.py](https://github.com/OHF-Voice/piper1-gpl/blob/30dbae43de808be99772ec9b5563dde1b3cec483/tests/test_download_voices.py)
- [tests/test_espeak_data_dir.py](https://github.com/OHF-Voice/piper1-gpl/blob/30dbae43de808be99772ec9b5563dde1b3cec483/tests/test_espeak_data_dir.py)
- [tests/test_espeak_phonemizer.py](https://github.com/OHF-Voice/piper1-gpl/blob/30dbae43de808be99772ec9b5563dde1b3cec483/tests/test_espeak_phonemizer.py)
- [tests/test_hebrew_phonemizer.py](https://github.com/OHF-Voice/piper1-gpl/blob/30dbae43de808be99772ec9b5563dde1b3cec483/tests/test_hebrew_phonemizer.py)

本类识别 49 条。
