# GPU 专用案例的恢复入口

Ubuntu 工作站已实测 NVIDIA 驱动 `595.112.13` 和 RTX 5080 的原生 CUDA 运算。五个项目还需分别核对运行依赖、公开样例及模型访问。 [驱动恢复实测](nvidia-driver-20261230.md)

| 项目 | 当前查证 | 官方案例进度 |
| --- | --- | --- |
| P034 SAM 3 | Python 3.12 与 PyTorch CUDA 张量探针通过 | 匿名访问官方权重返回 HTTP 401，分割案例等待已授权权重。 [项目记录](../projects/W06/P034/reproduction.md) |
| P039 FoundationStereo | PyTorch 2.7.0 和 CUDA 12.8 的原生矩阵乘法通过 | 作者发布的 ViT-S 权重正在校验下载。 [固定提交入口](https://github.com/NVlabs/FoundationStereo/blob/6e8806816b533e4d13ddbb95ffa907b797060a62/scripts/run_demo.py#L66) |
| P042 FoundationPose | 估计器在构建阶段将网格及位姿候选放入 CUDA，并依赖渲染与神经细化路径 | 执行官方 RGB-D 首帧配准和后续跟踪，记录 4×4 物体到相机变换与失配诊断。[固定提交入口](https://github.com/NVlabs/FoundationPose/blob/a1b694b83e633c2cb6115b9063d940a687759392/estimater.py#L59) |
| P048 nvblox | CUDA 13.0 构建 `sm_120` 成功 | 官方面和球场景 10 项、Mapper 11 项、无效深度 5 项均通过。 [项目记录](../projects/W12/P048/reproduction.md) |
| P017 Isaac Lab | GPU 张量探针通过，固定默认分支目标为 Isaac Sim 6.3 | 本机 4.5 运行时用同一上游的兼容发行源码另行核验。 [固定提交说明](https://github.com/isaac-sim/IsaacLab/blob/9ac1da9d12192428ccf6f27a22f057e5aa812655/README.md#L20) |
