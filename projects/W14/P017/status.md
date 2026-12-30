# W14 P017 逐仓验收

提交 `9ac1da9d12192428ccf6f27a22f057e5aa812655`。 [上游仓库](https://github.com/isaac-sim/IsaacLab)

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W14/P017/checkout.json) |
| 环境 | 待执行 | — |
| 源码分析 | 通过 | [source.md](../../../projects/W14/P017/source.md) |
| 官方案例 | 受阻 | [reproduction.md](../../../projects/W14/P017/reproduction.md) · [nvidia-driver-20261230.md](../../../reports/nvidia-driver-20261230.md) · [gpu-prerequisites.md](../../../reports/gpu-prerequisites.md) |
| 上游测试 | 待执行 | — |
| 课程自动化 | 待执行 | — |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md)

- P017 W14 指定的 GPU 并行训练及 CUDA Cartpole 确定性对照待驱动可用。Newton CPU 单测仍待部署。
- P017 识别到 RTX 5080（PCI 10de:2c02）。活动内核 6.8.0-149-generic 未绑定 NVIDIA 模块，nvidia-smi 退出 9。NoNewPrivs=1 阻止本会话提权，驱动尚未安装。
