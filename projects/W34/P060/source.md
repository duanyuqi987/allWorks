# P060 Fish Speech 源码导读

锁定提交 `0f8a12e8a651062fdee9c33a894bdccd3a8513f1`。本次验证 S2 Pro 官方 codec 的 CPU 路径。

| 文件 | 调用链 |
| --- | --- |
| [权重装载](../../../upstream/W34/P060/fish_speech/models/dac/inference.py#L21) | Hydra 装配模型，读取发布检查点并切换到 CPU 推理。 |
| [音频入口](../../../upstream/W34/P060/fish_speech/models/dac/inference.py#L71) | 读取 WAV、单声道化和重采样，VQ 编码后保存整数索引，解码生成 WAV。 |
| [索引入口](../../../upstream/W34/P060/fish_speech/models/dac/inference.py#L101) | 读取已有二维码流，将同一解码器用于重建。 |
| [codec 模型配置](../../../upstream/W34/P060/fish_speech/configs/modded_dac_vq.yaml) | 指定编码器、解码器与残差量化参数。 |

输出音频的采样率由 codec 模型决定。输入通过的样本数与量化步长共同决定索引帧数。
