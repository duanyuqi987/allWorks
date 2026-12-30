# W15 P022 逐仓验收

提交 `ae46e201c85a2b17e7f2cea59a441dae7ea88a8f`。 [上游仓库](https://github.com/roboterax/humanoid-gym)

案例环境为 仿真。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W15/P022/checkout.json) |
| 环境 | 通过 | [pip-freeze.txt](../../../runs/W15/P022/20261230T013817Z-env.V8Lzco/pip-freeze.txt) · [exit-code.txt](../../../runs/W15/P022/20261230T013817Z-env.V8Lzco/exit-code.txt) |
| 源码分析 | 通过 | [source.md](../../../projects/W15/P022/source.md) |
| 官方案例 | 通过 | [metrics.json](../../../runs/W15/P022/20261230T013929Z-official.I0afoA/metrics.json) · [metrics.json](../../../runs/W15/P022/20261230T013931Z-official.vPvBIG/metrics.json) · [exit-code.txt](../../../runs/W15/P022/20261230T013929Z-official.I0afoA/exit-code.txt) · [exit-code.txt](../../../runs/W15/P022/20261230T013931Z-official.vPvBIG/exit-code.txt) |
| 上游测试 | 无独立测试 | [source.md](../../../projects/W15/P022/source.md) |
| 课程自动化 | 通过 | [exit-code.txt](../../../runs/W15/P022/20261230T013933Z-contract.N8bCae/exit-code.txt) · [stderr.log](../../../runs/W15/P022/20261230T013933Z-contract.N8bCae/stderr.log) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P022 官方发布的 XBot-L 模型在 CPU 平地完成 2000 物理步与 200 策略更新。重跑轨迹字节相等。课程断言 2 项，上游该路径使用运行案例验证。
