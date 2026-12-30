# W21 P010 逐仓验收

提交 `e0816c957602789200ae5ba0af45217f0f2f1db4`。 [上游仓库](https://github.com/mavlink/qgroundcontrol)

案例环境为 仿真。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W21/P010/checkout.json) |
| 环境 | 通过 | [exit-code.txt](../../../runs/W21/P010/20261230T014138Z-env.vDlWKA/exit-code.txt) · [argv.sh](../../../runs/W21/P010/20261230T014138Z-env.vDlWKA/argv.sh) · [stdout.log](../../../runs/W21/P010/20261230T014138Z-env.vDlWKA/stdout.log) |
| 源码分析 | 通过 | [source.md](../../../projects/W21/P010/source.md) |
| 官方案例 | 通过 | [exit-code.txt](../../../runs/W21/P010/20261230T021016Z-official.dCyHzW/exit-code.txt) · [argv.sh](../../../runs/W21/P010/20261230T021016Z-official.dCyHzW/argv.sh) · [stdout.log](../../../runs/W21/P010/20261230T021016Z-official.dCyHzW/stdout.log) |
| 上游测试 | 通过 | [exit-code.txt](../../../runs/W21/P010/20261230T020100Z-upstream-test.OxOdVC/exit-code.txt) · [argv.sh](../../../runs/W21/P010/20261230T020100Z-upstream-test.OxOdVC/argv.sh) · [stderr.log](../../../runs/W21/P010/20261230T020100Z-upstream-test.OxOdVC/stderr.log) |
| 课程自动化 | 通过 | [exit-code.txt](../../../runs/W21/P010/20261230T021303Z-contract.pNktDf/exit-code.txt) · [argv.sh](../../../runs/W21/P010/20261230T021303Z-contract.pNktDf/argv.sh) · [stdout.log](../../../runs/W21/P010/20261230T021303Z-contract.pNktDf/stdout.log) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P010 QGC v5.0.8 官方启动自检和回环发现实际 ArduCopter 通过，断链工具栏显示 Comms Lost。
