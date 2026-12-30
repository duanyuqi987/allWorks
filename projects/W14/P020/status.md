# W14 P020 逐仓验收

提交 `8fa29acc6fd1910c3d9659eef6310bdd301cde0a`。 [上游仓库](https://github.com/leggedrobotics/legged_gym)

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W14/P020/checkout.json) |
| 环境 | 受阻 | [pip-freeze.txt](../../../runs/W14/P020/20261230T013224Z-env.qixGEp/pip-freeze.txt) |
| 源码分析 | 通过 | [source.md](../../../projects/W14/P020/source.md) |
| 官方案例 | 受阻 | [stderr.log](../../../runs/W14/P020/20261230T013258Z-official.wM3LZf/stderr.log) |
| 上游测试 | 受阻 | [stderr.log](../../../runs/W14/P020/20261230T013258Z-upstream-test.kWPUEd/stderr.log) |
| 课程自动化 | 通过 | [exit-code.txt](../../../runs/W14/P020/20261230T013259Z-contract.mmucwL/exit-code.txt) · [stderr.log](../../../runs/W14/P020/20261230T013259Z-contract.mmucwL/stderr.log) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P020 CPU 下证实上游奖励三项断言通过。官方 ANYmal CPU 训练及零动作测试均止于 Isaac Gym 导入。
- P020 锁定仓库指向 Isaac Gym Preview 3，NVIDIA 已停止公开提供该版。Preview 4 涉及独立许可及接口兼容性验证。
