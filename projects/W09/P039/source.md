# P039 FoundationStereo 源码学习记录

源码锁定在 `6e8806816b533e4d13ddbb95ffa907b797060a62`。

1. 官方入口读取并缩放已校正的左右图像，固定随机种子，载入模型并把图像组装成 NCHW 张量。输入补齐到 32 的倍数，推理后还原像素网格。 [scripts/run_demo.py:49](https://github.com/NVlabs/FoundationStereo/blob/6e8806816b533e4d13ddbb95ffa907b797060a62/scripts/run_demo.py#L49)
2. 模型联合提取左右特征，拼接分组相关体与连接体。初始视差来自概率体的期望，随后反复查询几何体并用 GRU 更新。测试模式只返回最终上采样结果。 [core/foundation_stereo.py:200](https://github.com/NVlabs/FoundationStereo/blob/6e8806816b533e4d13ddbb95ffa907b797060a62/core/foundation_stereo.py#L200)
3. 深度等于以像素计的焦距乘以基线再除以像素视差。缩放图像时同步缩放内参。不可见匹配会被剔除，点云只保留正深度且距相机不超过阈值的点。 [scripts/run_demo.py:97](https://github.com/NVlabs/FoundationStereo/blob/6e8806816b533e4d13ddbb95ffa907b797060a62/scripts/run_demo.py#L97)

上游示例把网络和输入明确移至 CUDA。待复验时对同一校正双目样本分开检查平视差的深度尺度、越界匹配和点云尺寸。
