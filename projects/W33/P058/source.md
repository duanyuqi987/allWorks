# P058 Piper 源码学习记录

源队列提交为 30dbae43de808be99772ec9b5563dde1b3cec483。使用 piper-tts 1.9.3 发行包，发行标签指向 1b1c60ceee4f1c861f1159aaae03d05050c2999c。两个提交的 src、libpiper 和 setup.py 内容一致。[发布版本](https://github.com/OHF-Voice/piper1-gpl/tree/1b1c60ceee4f1c861f1159aaae03d05050c2999c)

1. Python CLI 读入文本、加载 ONNX 和其中声明的语音配置，句子级语音块写入 WAV。音色的采样率来自配置中的音频字段。[CLI](https://github.com/OHF-Voice/piper1-gpl/blob/1b1c60ceee4f1c861f1159aaae03d05050c2999c/src/piper_tts/__main__.py#L200)
2. PiperVoice.phonemize 根据模型配置选择音素类型。中文选择 pinyin，依赖 g2pW 以及数字读法规则，后续把音素映射到模型 ID。[音素分派](https://github.com/OHF-Voice/piper1-gpl/blob/1b1c60ceee4f1c861f1159aaae03d05050c2999c/src/piper_tts/voice.py#L291) · [中文前端](https://github.com/OHF-Voice/piper1-gpl/blob/1b1c60ceee4f1c861f1159aaae03d05050c2999c/src/piper_tts/phonemize_chinese.py#L210)
3. synthesize_wav 将 ONNX 推理得到的浮点波形量化为 PCM，并以配置指定的采样率写盘。测试检查音素类型和 WAV 数据。公开 huayan 语音模型卡列出的数据集许可为 Unknown，本轮只用于本地学习。[WAV 写出](https://github.com/OHF-Voice/piper1-gpl/blob/1b1c60ceee4f1c861f1159aaae03d05050c2999c/src/piper_tts/voice.py#L585) · [模型卡](https://huggingface.co/rhasspy/piper-voices/blob/b35e8d70c72a6e090b48d2886a80bce91d8a9593/zh/zh_CN/huayan/medium/MODEL_CARD)
