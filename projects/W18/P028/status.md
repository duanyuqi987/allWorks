# W18 P028 逐仓验收

提交 `750f1fa052641f0fde43669d50cb4e407dabe6c8`。 [上游仓库](https://github.com/LeCAR-Lab/human2humanoid)

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W18/P028/checkout.json) |
| 环境 | 受阻 | [pip-freeze.txt](../../../runs/W18/P028/20261230T015908Z-env.92W3Lp/pip-freeze.txt) |
| 源码分析 | 通过 | [source.md](../../../projects/W18/P028/source.md) |
| 官方案例 | 受阻 | [stderr.log](../../../runs/W18/P028/20261230T015922Z-official.0IrINy/stderr.log) |
| 上游测试 | 无独立测试 | [source.md](../../../projects/W18/P028/source.md) |
| 课程自动化 | 通过 | [stderr.log](../../../runs/W18/P028/20261230T015922Z-contract.Rn6wtg/stderr.log) · [exit-code.txt](../../../runs/W18/P028/20261230T015922Z-contract.Rn6wtg/exit-code.txt) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P028 官方 H1 学生回放缺 Isaac Gym。原版 RSL-RL 的观察、动作和 GAE 边界 CPU 断言 2 项通过。
- P028 官方 H1 遥操作回放缺少 Isaac Gym Preview 4；获取许可、兼容环境和相应学生策略后复验。
