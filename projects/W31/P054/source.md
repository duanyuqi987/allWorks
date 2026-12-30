# P054 sherpa-onnx 源码学习记录

使用 2.0.4 发行版与对应 C++ 源码，CPU ONNXRuntime 推理。最初的默认分支快照保存在同项目的 checkout-initial.json。

1. Python OfflineRecognizer.from_whisper 组装模型、令牌、CPU 提供者和特征配置，再将调用交给绑定的识别器。[配置构造](https://github.com/k2-fsa/sherpa-onnx/blob/4d40f91e0ddedf4bc7937aee5a2ca5862785a745/sherpa-onnx/python/sherpa_onnx/offline_recognizer.py#L1302)
2. OfflineStream 接受原始采样率与归一到 [-1,1] 的浮点 PCM。与模型特征采样率不一致时创建重采样器，然后提取 fbank。[输入和重采样](https://github.com/k2-fsa/sherpa-onnx/blob/4d40f91e0ddedf4bc7937aee5a2ca5862785a745/sherpa-onnx/csrc/offline-stream.cc#L150)
3. decode_stream 让上游模型生成文本与 token。当前官方 INT8 权重启用文本输出，上游测试明确检查关闭时间戳时的空数组。本轮用另一份 8 kHz 音频覆盖速率变化。[解码入口](https://github.com/k2-fsa/sherpa-onnx/blob/4d40f91e0ddedf4bc7937aee5a2ca5862785a745/sherpa-onnx/python/sherpa_onnx/offline_recognizer.py#L2059) · [上游时间戳断言](https://github.com/k2-fsa/sherpa-onnx/blob/4d40f91e0ddedf4bc7937aee5a2ca5862785a745/python-api-examples/test-whisper-timestamps.py#L56)
