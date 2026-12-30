# W15 P021 逐仓验收

提交 `276801e46c5d433564f24658bac64f254b7d2d4b`。 [上游仓库](https://github.com/unitreerobotics/unitree_rl_gym)

案例环境为 仿真。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W15/P021/checkout.json) |
| 环境 | 通过 | [pip-freeze.txt](../../../runs/W15/P021/20261230T013406Z-env.Rc68Sd/pip-freeze.txt) · [exit-code.txt](../../../runs/W15/P021/20261230T013406Z-env.Rc68Sd/exit-code.txt) |
| 源码分析 | 通过 | [source.md](../../../projects/W15/P021/source.md) |
| 官方案例 | 通过 | [exit-code.txt](../../../runs/W15/P021/20261230T013449Z-official.BY2EdL/exit-code.txt) · [metrics.json](../../../runs/W15/P021/20261230T013449Z-official.BY2EdL/metrics.json) · [metrics.json](../../../runs/W15/P021/20261230T013515Z-official.BqbcQR/metrics.json) · [exit-code.txt](../../../runs/W15/P021/20261230T013515Z-official.BqbcQR/exit-code.txt) |
| 上游测试 | 无独立测试 | [source.md](../../../projects/W15/P021/source.md) |
| 课程自动化 | 通过 | [exit-code.txt](../../../runs/W15/P021/20261230T013529Z-contract.HEeaG6/exit-code.txt) · [stderr.log](../../../runs/W15/P021/20261230T013529Z-contract.HEeaG6/stderr.log) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P021 G1 官方 Sim2Sim 在 CPU 完成 1000 物理步与 100 次策略更新。独立轨迹字节一致，两项课程断言通过。上游该路径提供运行案例，没有独立测试套件。
