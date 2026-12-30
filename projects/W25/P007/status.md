# W25 P007 逐仓验收

提交 `4d7e86cbf0b5f872937e81d8bad69171263b1b16`。 [上游仓库](https://github.com/ExpressLRS/ExpressLRS)

案例环境为 CPU。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W25/P007/checkout.json) |
| 环境 | 通过 | [exit-code.txt](../../../runs/W25/P007/20261230T014529Z-env.h2BDop/exit-code.txt) · [argv.sh](../../../runs/W25/P007/20261230T014529Z-env.h2BDop/argv.sh) · [stdout.log](../../../runs/W25/P007/20261230T014529Z-env.h2BDop/stdout.log) · [stderr.log](../../../runs/W25/P007/20261230T014529Z-env.h2BDop/stderr.log) |
| 源码分析 | 通过 | [source.md](../../../projects/W25/P007/source.md) |
| 官方案例 | 通过 | [exit-code.txt](../../../runs/W25/P007/20261230T015509Z-official.mM2kCR/exit-code.txt) · [argv.sh](../../../runs/W25/P007/20261230T015509Z-official.mM2kCR/argv.sh) · [stdout.log](../../../runs/W25/P007/20261230T015509Z-official.mM2kCR/stdout.log) |
| 上游测试 | 通过 | [exit-code.txt](../../../runs/W25/P007/20261230T015203Z-upstream-test.BvPQvV/exit-code.txt) · [argv.sh](../../../runs/W25/P007/20261230T015203Z-upstream-test.BvPQvV/argv.sh) · [stdout.log](../../../runs/W25/P007/20261230T015203Z-upstream-test.BvPQvV/stdout.log) |
| 课程自动化 | 通过 | [exit-code.txt](../../../runs/W25/P007/20261230T015509Z-contract.FODORG/exit-code.txt) · [argv.sh](../../../runs/W25/P007/20261230T015509Z-contract.FODORG/argv.sh) · [stdout.log](../../../runs/W25/P007/20261230T015509Z-contract.FODORG/stdout.log) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P007 ExpressLRS 原生目标构建完成，FIFO 8 项、全量 254 项、遥测断言 14 项通过。
