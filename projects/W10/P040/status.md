# W10 P040 逐仓验收

提交 `a288dd0f14786c93483e45524328726ab7b1b4ce`。 [上游仓库](https://github.com/facebookresearch/vggt)

案例环境为 CPU。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W10/P040/checkout.json) |
| 环境 | 通过 | [exit-code.txt](../../../runs/W10/P040/20261230T013209Z-env.uGLEr7/exit-code.txt) · [pip-freeze.txt](../../../runs/W10/P040/20261230T013209Z-env.uGLEr7/pip-freeze.txt) |
| 源码分析 | 通过 | [source.md](../../../projects/W10/P040/source.md) |
| 官方案例 | 通过 | [exit-code.txt](../../../runs/W10/P040/20261230T022721Z-official.bZUkyd/exit-code.txt) · [metrics.json](../../../runs/W10/P040/20261230T022721Z-official.bZUkyd/metrics.json) · [inputs.sha256](../../../runs/W10/P040/20261230T022721Z-official.bZUkyd/inputs.sha256) |
| 上游测试 | 无独立测试 | [source.md](../../../projects/W10/P040/source.md) |
| 课程自动化 | 通过 | [exit-code.txt](../../../runs/W10/P040/20261230T022907Z-contract.MzjAdd/exit-code.txt) · [metrics.json](../../../runs/W10/P040/20261230T022907Z-contract.MzjAdd/metrics.json) · [stdout.log](../../../runs/W10/P040/20261230T022907Z-contract.MzjAdd/stdout.log) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P040 VGGT 官方 kitchen 两图在 CPU 输出相机、正深度和点图。点图重投影误差 P95 8.879 px，深度反投影一致性 0.0000574 px。独立复跑的几何档案逐字节一致，两项非法输入断言通过。
