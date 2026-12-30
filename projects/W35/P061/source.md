# P061 Moshi Mimi 源码学习记录

固定提交 `e6a55d2722a65870ef52a6c9f6ecfc0e90f38362`。实际运行的是官方 Mimi 语音编码器与解码器。

1. get_mimi 组装 SEANet、投影 Transformer、残差向量量化器，并在所选设备加载 safetensors。默认 24 kHz、12.5 帧/s，使用 8 个码本。 [模型加载](https://github.com/kyutai-labs/moshi/blob/e6a55d2722a65870ef52a6c9f6ecfc0e90f38362/moshi/moshi/models/loaders.py#L323)
2. 官方脚本读取输入并重采样，每次传入 1920 样本。输出编码形状为批次、码本数、时间帧数，再逐帧和批量两次解码。 [官方流式样例](https://github.com/kyutai-labs/moshi/blob/e6a55d2722a65870ef52a6c9f6ecfc0e90f38362/scripts/mimi_streaming_test.py#L48) · [编码与解码](https://github.com/kyutai-labs/moshi/blob/e6a55d2722a65870ef52a6c9f6ecfc0e90f38362/moshi/moshi/models/compression.py#L376)
3. 上游流式卷积断言比较分块和整段的形状及输出。课程包装器还验证两种解码的声道、采样率和样本数。 [上游卷积测试](https://github.com/kyutai-labs/moshi/blob/e6a55d2722a65870ef52a6c9f6ecfc0e90f38362/moshi/moshi/modules/conv_test.py#L86)
