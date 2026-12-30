# W36 P064 逐仓验收

提交 `2679150eefca398121e6d8685977dd139aee73b0`。 [上游仓库](https://github.com/pollen-robotics/reachy_mini_conversation_app)

案例环境为 仿真。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W36/P064/checkout.json) |
| 环境 | 通过 | [pip-freeze.txt](../../../runs/W36/P064/20261230T023425Z-env.7VpzQx/pip-freeze.txt) · [exit-code.txt](../../../runs/W36/P064/20261230T023425Z-env.7VpzQx/exit-code.txt) |
| 源码分析 | 通过 | [source.md](../../../projects/W36/P064/source.md) |
| 官方案例 | 通过 | [metrics.json](../../../runs/W36/P064/20261230T023711Z-official.1mCWzl/metrics.json) · [exit-code.txt](../../../runs/W36/P064/20261230T023711Z-official.1mCWzl/exit-code.txt) |
| 上游测试 | 通过 | [stdout.log](../../../runs/W36/P064/20261230T023903Z-upstream-test.9WMajd/stdout.log) · [exit-code.txt](../../../runs/W36/P064/20261230T023903Z-upstream-test.9WMajd/exit-code.txt) |
| 课程自动化 | 通过 | [metrics.json](../../../runs/W36/P064/20261230T023711Z-contract.9MNOEO/metrics.json) · [exit-code.txt](../../../runs/W36/P064/20261230T023711Z-contract.9MNOEO/exit-code.txt) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P064 官方 MuJoCo 模拟器启动，SDK 读取 7 个头关节，conversation app 的 UI 和本地 WebSocket 协议通过。上游 862 项通过，课程 RPC 负例通过。未接入语音模型或硬件。
