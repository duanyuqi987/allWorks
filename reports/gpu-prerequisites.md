# GPU 专用案例的恢复入口

Ubuntu 工作站已实测 NVIDIA 驱动 `595.112.13` 和 RTX 5080 的原生 CUDA 运算。五个项目还需分别核对运行依赖、公开样例及模型访问。 [驱动恢复实测](nvidia-driver-20261230.md)

| 项目 | 当前查证 | 官方案例进度 |
| --- | --- | --- |
| P034 SAM 3 | Python 3.12 与 PyTorch CUDA 张量探针通过 | 匿名访问官方权重返回 HTTP 401，分割案例等待已授权权重。 [项目记录](../projects/W06/P034/reproduction.md) |
| P039 FoundationStereo | 作者发布 ViT-S 权重已校验，CUDA 推理通过 | 官方双目输入产生米制深度和 117,465 点的点云，独立复跑的有效深度差为 0。 [项目记录](../projects/W09/P039/reproduction.md) |
| P042 FoundationPose | CUDA 12.8 扩展与官方评分、细化权重已核验 | 原版官方 mustard0 两帧完成注册和跟踪，产出两份物体相对相机的刚体变换。 [项目记录](../projects/W09/P042/reproduction.md) |
| P048 nvblox | CUDA 13.0 构建 `sm_120` 成功 | 官方面和球场景 10 项、Mapper 11 项、无效深度 5 项均通过。 [项目记录](../projects/W12/P048/reproduction.md) |
| P017 Isaac Lab | 同一上游 v2.3.1 和 Isaac Sim 4.5 配对，GPU PhysX 已实测 | 双环境 Cartpole 训练 32 步、一轮 PPO，两次回放各 20 步。默认分支 3.1 的配套运行时尚待复跑。 [项目记录](../projects/W14/P017/reproduction.md) |
