# W06 P034 逐仓验收

提交 `8a0d491a3db545df8ef4a72893a01dbb5de8a33d`。 [上游仓库](https://github.com/facebookresearch/sam3)

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W06/P034/checkout.json) |
| 环境 | 受阻 | [stdout.log](../../../runs/W06/P034/20261229T100156Z-env.va45zR/stdout.log) |
| 源码分析 | 通过 | [source.md](../../../projects/W06/P034/source.md) |
| 官方案例 | 受阻 | [reproduction.md](../../../projects/W06/P034/reproduction.md) · [nvidia-driver-20261230.md](../../../reports/nvidia-driver-20261230.md) |
| 上游测试 | 待执行 | — |
| 课程自动化 | 待执行 | — |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md)

- P034 已确认上游图像预处理、提示、掩膜坐标和测试入口。
- P034 NVIDIA 设备驱动探针退出码 9，模型访问尚未验明。
- P034 识别到 RTX 5080（PCI 10de:2c02）。活动内核 6.8.0-149-generic 未绑定 NVIDIA 模块，nvidia-smi 退出 9。NoNewPrivs=1 阻止本会话提权，驱动尚未安装。
