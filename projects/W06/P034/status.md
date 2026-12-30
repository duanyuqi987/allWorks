# W06 P034 逐仓验收

提交 `8a0d491a3db545df8ef4a72893a01dbb5de8a33d`。 [上游仓库](https://github.com/facebookresearch/sam3)

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W06/P034/checkout.json) |
| 环境 | 受阻 | [exit-code.txt](../../../runs/W06/P034/20261230T064735Z-env.f7ESFf/exit-code.txt) · [stdout.log](../../../runs/W06/P034/20261230T064735Z-env.f7ESFf/stdout.log) |
| 源码分析 | 通过 | [source.md](../../../projects/W06/P034/source.md) |
| 官方案例 | 受阻 | [reproduction.md](../../../projects/W06/P034/reproduction.md) · [nvidia-driver-20261230.md](../../../reports/nvidia-driver-20261230.md) · [exit-code.txt](../../../runs/W06/P034/20261230T064735Z-official.goPHXE/exit-code.txt) · [stdout.log](../../../runs/W06/P034/20261230T064735Z-official.goPHXE/stdout.log) |
| 上游测试 | 待执行 | — |
| 课程自动化 | 待执行 | — |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md)

- P034 RTX 5080 的 Python 3.12 / PyTorch 2.8 CUDA 张量探针通过。SAM 3 官方权重匿名访问返回 HTTP 401。
- P034 SAM 3 官方模型访问需要授权，目前图像推理未运行。
