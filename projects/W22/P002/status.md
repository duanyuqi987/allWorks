# W22 P002 逐仓验收

提交 `c48f309951ac40de8e596585094d78eda64bd524`。 [上游仓库](https://github.com/ArduPilot/ardupilot)

案例环境为 仿真。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W22/P002/checkout.json) |
| 环境 | 通过 | [exit-code.txt](../../../runs/W22/P002/20261230T013859Z-env.HnQcsW/exit-code.txt) · [argv.sh](../../../runs/W22/P002/20261230T013859Z-env.HnQcsW/argv.sh) · [stdout.log](../../../runs/W22/P002/20261230T013859Z-env.HnQcsW/stdout.log) · [stderr.log](../../../runs/W22/P002/20261230T013859Z-env.HnQcsW/stderr.log) · [exit-code.txt](../../../runs/W22/P002/20261230T013909Z-build.zq8MvJ/exit-code.txt) · [argv.sh](../../../runs/W22/P002/20261230T013909Z-build.zq8MvJ/argv.sh) · [stdout.log](../../../runs/W22/P002/20261230T013909Z-build.zq8MvJ/stdout.log) |
| 源码分析 | 通过 | [source.md](../../../projects/W22/P002/source.md) |
| 官方案例 | 通过 | [exit-code.txt](../../../runs/W22/P002/20261230T014330Z-official.Y8Ol6j/exit-code.txt) · [argv.sh](../../../runs/W22/P002/20261230T014330Z-official.Y8Ol6j/argv.sh) · [stdout.log](../../../runs/W22/P002/20261230T014330Z-official.Y8Ol6j/stdout.log) |
| 上游测试 | 通过 | [exit-code.txt](../../../runs/W22/P002/20261230T014330Z-upstream-test.aHctMj/exit-code.txt) · [argv.sh](../../../runs/W22/P002/20261230T014330Z-upstream-test.aHctMj/argv.sh) · [stdout.log](../../../runs/W22/P002/20261230T014330Z-upstream-test.aHctMj/stdout.log) |
| 课程自动化 | 通过 | [exit-code.txt](../../../runs/W22/P002/20261230T014529Z-contract.d8rsYD/exit-code.txt) · [argv.sh](../../../runs/W22/P002/20261230T014529Z-contract.d8rsYD/argv.sh) · [stdout.log](../../../runs/W22/P002/20261230T014529Z-contract.d8rsYD/stdout.log) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P002 ArduCopter SITL 正常和禁用模拟 GPS 边界均通过，每次取得 12 条前进的姿态时间戳。上游 AP_Math 30 项通过。
