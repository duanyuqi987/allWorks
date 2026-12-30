# W16 P024 逐仓验收

提交 `663605c5e1ac1a2cf1b6c05e331ac262e41718fb`。 [上游仓库](https://github.com/robfiras/loco-mujoco)

案例环境为 仿真。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W16/P024/checkout.json) |
| 环境 | 通过 | [pip-freeze.txt](../../../runs/W16/P024/20261230T020524Z-env.oI6ciS/pip-freeze.txt) · [exit-code.txt](../../../runs/W16/P024/20261230T020524Z-env.oI6ciS/exit-code.txt) |
| 源码分析 | 通过 | [source.md](../../../projects/W16/P024/source.md) |
| 官方案例 | 通过 | [metrics.json](../../../runs/W16/P024/20261230T020925Z-official.4GXMaW/metrics.json) · [metrics.json](../../../runs/W16/P024/20261230T020933Z-official.aGdC1B/metrics.json) · [exit-code.txt](../../../runs/W16/P024/20261230T020925Z-official.4GXMaW/exit-code.txt) · [exit-code.txt](../../../runs/W16/P024/20261230T020933Z-official.aGdC1B/exit-code.txt) |
| 上游测试 | 通过 | [stdout.log](../../../runs/W16/P024/20261230T020715Z-upstream-test.zkIRsE/stdout.log) · [exit-code.txt](../../../runs/W16/P024/20261230T020715Z-upstream-test.zkIRsE/exit-code.txt) |
| 课程自动化 | 通过 | [stderr.log](../../../runs/W16/P024/20261230T020942Z-contract.B65oDP/stderr.log) · [exit-code.txt](../../../runs/W16/P024/20261230T020942Z-contract.B65oDP/exit-code.txt) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P024 官方 UnitreeH1 squat 轨迹在 CPU 回放 64 帧，19 个驱动关节，两次结果字节一致。上游 9 项及课程 2 项通过。
