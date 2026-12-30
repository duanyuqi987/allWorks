# P037 Depth Anything V2 源码学习记录

提交 a561b849ebae10a6f5ef49e26c83cbbcd36c71bf。运行官方 Small 相对深度权重，适用 Apache-2.0。[对应模型](https://huggingface.co/depth-anything/Depth-Anything-V2-Small)

1. run.py 选择设备和编码器，加载指定权重，读取图像并调用 infer_image。保存的 PNG 经过逐图最小、最大值归一化，美化图不保存浮点尺度。[官方图像入口](https://github.com/DepthAnything/Depth-Anything-V2/blob/a561b849ebae10a6f5ef49e26c83cbbcd36c71bf/run.py#L29)
2. image2tensor 完成输入颜色变换、图像归一化、按 14 像素的 patch 步长缩放。forward 从 DINOv2 中间层取特征，DPTHead 做多尺度融合和非负输出，infer_image 将预测插回原图尺寸。[输入与推理](https://github.com/DepthAnything/Depth-Anything-V2/blob/a561b849ebae10a6f5ef49e26c83cbbcd36c71bf/depth_anything_v2/dpt.py#L176) · [解码与上采样](https://github.com/DepthAnything/Depth-Anything-V2/blob/a561b849ebae10a6f5ef49e26c83cbbcd36c71bf/depth_anything_v2/dpt.py#L117)
3. 已锁定的根目录提供使用脚本及独立的 metric_depth 工程，当前未发现独立上游单元测试入口。课程检查浮点输出是否有限、对应原图分辨率、是否变化，另核验非方形输入符合 patch 尺寸约束。[官方仓库树](https://github.com/DepthAnything/Depth-Anything-V2/tree/a561b849ebae10a6f5ef49e26c83cbbcd36c71bf)

本例输出只用于同一图像的相对深度排序，米制深度用同周 P038 的输出另行验证。
