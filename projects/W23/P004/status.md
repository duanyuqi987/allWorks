# W23 P004 逐仓验收

提交 `2f0d231b12543fce8f1af7d49cadb72b33b456f0`。 [上游仓库](https://github.com/iNavFlight/inav)

案例环境为 仿真。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W23/P004/checkout.json) |
| 环境 | 通过 | [exit-code.txt](../../../runs/W23/P004/20261230T014054Z-env.Zqn5hh/exit-code.txt) · [argv.sh](../../../runs/W23/P004/20261230T014054Z-env.Zqn5hh/argv.sh) · [stdout.log](../../../runs/W23/P004/20261230T014054Z-env.Zqn5hh/stdout.log) · [exit-code.txt](../../../runs/W23/P004/20261230T014054Z-build.py1EUD/exit-code.txt) · [argv.sh](../../../runs/W23/P004/20261230T014054Z-build.py1EUD/argv.sh) · [stdout.log](../../../runs/W23/P004/20261230T014054Z-build.py1EUD/stdout.log) · [stderr.log](../../../runs/W23/P004/20261230T014054Z-build.py1EUD/stderr.log) |
| 源码分析 | 通过 | [source.md](../../../projects/W23/P004/source.md) |
| 官方案例 | 通过 | [exit-code.txt](../../../runs/W23/P004/20261230T014721Z-official.828Xo9/exit-code.txt) · [argv.sh](../../../runs/W23/P004/20261230T014721Z-official.828Xo9/argv.sh) · [stdout.log](../../../runs/W23/P004/20261230T014721Z-official.828Xo9/stdout.log) |
| 上游测试 | 通过 | [exit-code.txt](../../../runs/W23/P004/20261230T014250Z-upstream-test.rfPrjx/exit-code.txt) · [argv.sh](../../../runs/W23/P004/20261230T014250Z-upstream-test.rfPrjx/argv.sh) · [stdout.log](../../../runs/W23/P004/20261230T014250Z-upstream-test.rfPrjx/stdout.log) · [stderr.log](../../../runs/W23/P004/20261230T014250Z-upstream-test.rfPrjx/stderr.log) |
| 课程自动化 | 通过 | [exit-code.txt](../../../runs/W23/P004/20261230T014722Z-contract.mbedhe/exit-code.txt) · [argv.sh](../../../runs/W23/P004/20261230T014722Z-contract.mbedhe/argv.sh) · [stdout.log](../../../runs/W23/P004/20261230T014722Z-contract.mbedhe/stdout.log) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P004 原版 INAV Configurator-only SITL 返回 INAV 10.0.0，未知命令返回错误应答。上游 CTest 674 项通过。
