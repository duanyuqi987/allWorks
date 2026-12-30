# W20 P031 逐仓验收

提交 `83485ee431d67abd90f3d7032e917df368bef05f`。 [上游仓库](https://github.com/NVIDIA/Isaac-GR00T)

案例环境为 本地服务。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W20/P031/checkout.json) |
| 环境 | 通过 | [pip-freeze.txt](../../../runs/W20/P031/20261230T021546Z-env.yUx3zQ/pip-freeze.txt) · [exit-code.txt](../../../runs/W20/P031/20261230T021546Z-env.yUx3zQ/exit-code.txt) |
| 源码分析 | 通过 | [source.md](../../../projects/W20/P031/source.md) |
| 官方案例 | 通过 | [metrics.json](../../../runs/W20/P031/20261230T022847Z-official.2p6Sno/metrics.json) · [exit-code.txt](../../../runs/W20/P031/20261230T022847Z-official.2p6Sno/exit-code.txt) |
| 上游测试 | 通过 | [stdout.log](../../../runs/W20/P031/20261230T022803Z-upstream-test.JHhkIs/stdout.log) · [exit-code.txt](../../../runs/W20/P031/20261230T022803Z-upstream-test.JHhkIs/exit-code.txt) |
| 课程自动化 | 通过 | [metrics.json](../../../runs/W20/P031/20261230T022847Z-contract.Af1F3n/metrics.json) · [exit-code.txt](../../../runs/W20/P031/20261230T022847Z-contract.Af1F3n/exit-code.txt) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P031 官方 ReplayPolicy 回环服务通过，DROID 6 个动作块完全一致。上游 27 项和课程边界断言通过。N1.7 模型待授权与 CUDA。
