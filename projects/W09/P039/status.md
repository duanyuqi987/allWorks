# W09 P039 逐仓验收

提交 `6e8806816b533e4d13ddbb95ffa907b797060a62`。 [上游仓库](https://github.com/NVlabs/FoundationStereo)

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W09/P039/checkout.json) |
| 环境 | 待执行 | — |
| 源码分析 | 通过 | [source.md](../../../projects/W09/P039/source.md) |
| 官方案例 | 受阻 | [reproduction.md](../../../projects/W09/P039/reproduction.md) · [nvidia-driver-20261230.md](../../../reports/nvidia-driver-20261230.md) · [gpu-prerequisites.md](../../../reports/gpu-prerequisites.md) |
| 上游测试 | 待执行 | — |
| 课程自动化 | 待执行 | — |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md)

- P039 官方双目案例显式把张量移到 CUDA。工作站驱动探针退出 9。
- P039 识别到 RTX 5080（PCI 10de:2c02）。活动内核 6.8.0-149-generic 未绑定 NVIDIA 模块，nvidia-smi 退出 9。NoNewPrivs=1 阻止本会话提权，驱动尚未安装。
