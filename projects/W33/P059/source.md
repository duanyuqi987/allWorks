# P059 Kokoro 源码学习记录

锁定提交 `dfb907a02bba8152ca444717ca5d78747ccb4bec`。代码和 82M v1.0 公开权重均标注 Apache 2.0。CPU 案例使用美式英语 `af_heart`，输出 24 kHz 单声道。

1. KPipeline 执行文本分块和语音转音素，将音素、音色张量和语速交给模型。 [管线入口](https://github.com/hexgrad/kokoro/blob/dfb907a02bba8152ca444717ca5d78747ccb4bec/kokoro/pipeline.py#L361)
2. KModel 装载配置和张量权重，结合文本编码、韵律预测以及语音解码器，把音素发射为浮点波形。 [模型加载](https://github.com/hexgrad/kokoro/blob/dfb907a02bba8152ca444717ca5d78747ccb4bec/kokoro/model.py#L31) · [模型前向](https://github.com/hexgrad/kokoro/blob/dfb907a02bba8152ca444717ca5d78747ccb4bec/kokoro/model.py#L87)
3. 默认语音路径使用 TorchSTFT。可选无复数实现 CustomSTFT 用卷积与转置卷积实现变换，初始源码省略了单边频谱镜像权重和重叠归一，边缘裁剪还会截短未对齐窗口的输入。 [默认路径](https://github.com/hexgrad/kokoro/blob/dfb907a02bba8152ca444717ca5d78747ccb4bec/kokoro/istftnet.py#L289) · [可选实现](https://github.com/hexgrad/kokoro/blob/dfb907a02bba8152ca444717ca5d78747ccb4bec/kokoro/custom_stft.py#L70)
4. 上游测试检查默认窗和不同输入、窗长。课程补丁只在一次性源码副本补上归一和完整长度裁剪，供原测试回归对照。 [上游断言](https://github.com/hexgrad/kokoro/blob/dfb907a02bba8152ca444717ca5d78747ccb4bec/tests/test_custom_stft.py#L18) · [兼容补丁](custom-stft-compat.patch)
