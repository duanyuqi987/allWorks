# W12 P048 逐仓验收

提交 `5bd2d73da901ce0ba279c997a4c1f9f632b9309c`。 [上游仓库](https://github.com/nvidia-isaac/nvblox)

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W12/P048/checkout.json) |
| 环境 | 待执行 | — |
| 源码分析 | 通过 | [source.md](../../../projects/W12/P048/source.md) |
| 官方案例 | 受阻 | [reproduction.md](../../../projects/W12/P048/reproduction.md) · [nvidia-driver-20261230.md](../../../reports/nvidia-driver-20261230.md) · [gpu-prerequisites.md](../../../reports/gpu-prerequisites.md) |
| 上游测试 | 待执行 | — |
| 课程自动化 | 待执行 | — |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md)

- P048 官方构建要求 CUDA Toolkit。此工作站暂无可用 CUDA 运行态。
- P048 识别到 RTX 5080（PCI 10de:2c02）。活动内核 6.8.0-149-generic 未绑定 NVIDIA 模块，nvidia-smi 退出 9。NoNewPrivs=1 阻止本会话提权，驱动尚未安装。
