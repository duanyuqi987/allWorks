# W17 P026 逐仓验收

提交 `846988d433ce1f341e85ac6fbd2cd51911bb3341`。 [上游仓库](https://github.com/ZhengyiLuo/PHC)

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W17/P026/checkout.json) |
| 环境 | 受阻 | [pip-freeze.txt](../../../runs/W17/P026/20261230T015048Z-env.QYlP13/pip-freeze.txt) |
| 源码分析 | 通过 | [source.md](../../../projects/W17/P026/source.md) |
| 官方案例 | 受阻 | [stderr.log](../../../runs/W17/P026/20261230T015052Z-official.BDYU7p/stderr.log) |
| 上游测试 | 通过 | [stdout.log](../../../runs/W17/P026/20261230T015052Z-upstream-test.yXXmsw/stdout.log) · [exit-code.txt](../../../runs/W17/P026/20261230T015052Z-upstream-test.yXXmsw/exit-code.txt) |
| 课程自动化 | 通过 | [stderr.log](../../../runs/W17/P026/20261230T015053Z-contract.0hLNSo/stderr.log) · [exit-code.txt](../../../runs/W17/P026/20261230T015053Z-contract.0hLNSo/exit-code.txt) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P026 官方 PHC+ 单环境站姿评估受 Isaac Gym 缺失阻塞。上游旋转断言与课程 2 项 CPU 断言通过。
- P026 当前工作站缺失 Isaac Gym，官方站姿评估还需许可范围内的对应 SMPL 参数及模型资产。
