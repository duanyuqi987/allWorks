# P049 openWakeWord 源码学习记录

源码锁定在 `368c03716d1e92591906a84949bc477f3a834455`。默认输入是 16 kHz、有符号 16 位 PCM，推荐每帧 1280 个样本，即 80 ms。

1. Model 根据名称选择官方唤醒词，加载 ONNXRuntime 或 TensorFlow Lite 推理会话。[加载入口](https://github.com/dscripka/openWakeWord/blob/368c03716d1e92591906a84949bc477f3a834455/openwakeword/model.py#L38)
2. AudioFeatures 把波形转为 Mel 频谱，再取连续窗口计算语音嵌入。Model.predict 将近期嵌入交给分类器，并更新为连续帧维护的分数缓存。[Mel 计算](https://github.com/dscripka/openWakeWord/blob/368c03716d1e92591906a84949bc477f3a834455/openwakeword/utils.py#L180) · [逐帧分类](https://github.com/dscripka/openWakeWord/blob/368c03716d1e92591906a84949bc477f3a834455/openwakeword/model.py#L232)
3. predict_clip 负责解码、补零和分块。上游测试比较四种帧长的峰值，另断言两个推理后端都返回有效概率。本轮的静音控制每次重置模型内部历史。[文件接口](https://github.com/dscripka/openWakeWord/blob/368c03716d1e92591906a84949bc477f3a834455/openwakeword/model.py#L388) · [上游通过的测试](https://github.com/dscripka/openWakeWord/blob/368c03716d1e92591906a84949bc477f3a834455/tests/test_models.py#L49)
