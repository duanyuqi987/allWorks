# P040 VGGT 源码学习记录

课程锁定提交 `a288dd0f14786c93483e45524328726ab7b1b4ce`。官方快速开始的调用链为图像预处理、补丁编码、帧内和跨帧注意力、相机头、深度头、点图头。[上游快速开始](https://github.com/facebookresearch/vggt/blob/a288dd0f14786c93483e45524328726ab7b1b4ce/README.md#L57)

1. `load_and_preprocess_images` 把图像转为 RGB。默认 `crop` 路径将宽度缩放到 518 像素，对高度按 14 像素对齐，输出 `[S, 3, H, W]`。空列表和未知预处理模式抛出 `ValueError`。 [图像处理实现](https://github.com/facebookresearch/vggt/blob/a288dd0f14786c93483e45524328726ab7b1b4ce/vggt/utils/load_fn.py#L97)
2. `VGGT.forward` 为四维张量加批次维，`Aggregator.forward` 用固定均值和方差归一化，拼接相机令牌、注册令牌和图像补丁。聚合层交替执行帧内和跨帧注意力，再把指定层的拼接结果交给任务头。 [模型入口](https://github.com/facebookresearch/vggt/blob/a288dd0f14786c93483e45524328726ab7b1b4ce/vggt/models/vggt.py#L29) · [聚合器](https://github.com/facebookresearch/vggt/blob/a288dd0f14786c93483e45524328726ab7b1b4ce/vggt/models/aggregator.py#L187)
3. 相机头输出迭代后的九维编码。转换得到相机从世界变换 `T_C_W` 与以像素为单位的内参。深度和世界点图分别由 DPT 头输出。世界坐标中的平移及深度值由模型归一化场景确定，课程用例记录原值与几何形状。 [相机头](https://github.com/facebookresearch/vggt/blob/a288dd0f14786c93483e45524328726ab7b1b4ce/vggt/heads/camera_head.py#L73) · [相机编码转换](https://github.com/facebookresearch/vggt/blob/a288dd0f14786c93483e45524328726ab7b1b4ce/vggt/utils/pose_enc.py#L62) · [深度头](https://github.com/facebookresearch/vggt/blob/a288dd0f14786c93483e45524328726ab7b1b4ce/vggt/heads/dpt_head.py#L115)

锁定源码未见针对快速开始的独立测试套件。课程对照复跑真实权重的官方 `kitchen` 图像，检查张量形状、旋转正交性、有限数值、正深度和非法输入行为。 [课程断言](run_case.py)
