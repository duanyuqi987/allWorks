# P017 Isaac Lab 源码学习记录

源码锁定在 `9ac1da9d12192428ccf6f27a22f057e5aa812655`。

1. 训练脚本先设置 Warp 梯度代码生成开关，再把命令行交给统一分发层。该层用任务和学习库标识选择具体后端。 [scripts/reinforcement_learning/train.py:11](https://github.com/isaac-sim/IsaacLab/blob/9ac1da9d12192428ccf6f27a22f057e5aa812655/scripts/reinforcement_learning/train.py#L11)
2. RSL RL 后端解析任务，读取任务及代理配置并设置运行器。训练入口以最大迭代次数为边界，检查点恢复时把已有张量映射到当前进程设备。 [source/isaaclab_rl/isaaclab_rl/entrypoints/backends/train_rsl_rl.py:92](https://github.com/isaac-sim/IsaacLab/blob/9ac1da9d12192428ccf6f27a22f057e5aa812655/source/isaaclab_rl/isaaclab_rl/entrypoints/backends/train_rsl_rl.py#L92)
3. 上游确定性测试开两个 Cartpole 环境，执行两轮固定长度轨迹，逐项对比观察张量与奖励。此项显式使用 CUDA 多环境。 [source/isaaclab_tasks/test/core/test_environment_determinism.py:25](https://github.com/isaac-sim/IsaacLab/blob/9ac1da9d12192428ccf6f27a22f057e5aa812655/source/isaaclab_tasks/test/core/test_environment_determinism.py#L25)

本周 GPU 并行训练及其确定性对照因主机驱动受阻。当前提交存在个别 Newton CPU 单测，状态未将这些单测判为硬件不支持。
