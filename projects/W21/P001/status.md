# W21 P001 逐仓验收

提交 `24e09cf8a2cb710d6de7c30a10911fcdc08ff775`。 [上游仓库](https://github.com/PX4/PX4-Autopilot)

案例环境为 仿真。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W21/P001/checkout.json) |
| 环境 | 通过 | [exit-code.txt](../../../runs/W21/P001/20261230T013235Z-env.nCWyC1/exit-code.txt) · [argv.sh](../../../runs/W21/P001/20261230T013235Z-env.nCWyC1/argv.sh) · [stdout.log](../../../runs/W21/P001/20261230T013235Z-env.nCWyC1/stdout.log) · [stderr.log](../../../runs/W21/P001/20261230T013235Z-env.nCWyC1/stderr.log) · [exit-code.txt](../../../runs/W21/P001/20261230T014428Z-build.ANYUCr/exit-code.txt) · [argv.sh](../../../runs/W21/P001/20261230T014428Z-build.ANYUCr/argv.sh) · [stdout.log](../../../runs/W21/P001/20261230T014428Z-build.ANYUCr/stdout.log) · [stderr.log](../../../runs/W21/P001/20261230T014428Z-build.ANYUCr/stderr.log) |
| 源码分析 | 通过 | [source.md](../../../projects/W21/P001/source.md) |
| 官方案例 | 通过 | [exit-code.txt](../../../runs/W21/P001/20261230T014720Z-official.ZAuIhv/exit-code.txt) · [argv.sh](../../../runs/W21/P001/20261230T014720Z-official.ZAuIhv/argv.sh) · [stdout.log](../../../runs/W21/P001/20261230T014720Z-official.ZAuIhv/stdout.log) |
| 上游测试 | 通过 | [exit-code.txt](../../../runs/W21/P001/20261230T014932Z-upstream-test.uHMvv0/exit-code.txt) · [argv.sh](../../../runs/W21/P001/20261230T014932Z-upstream-test.uHMvv0/argv.sh) · [stdout.log](../../../runs/W21/P001/20261230T014932Z-upstream-test.uHMvv0/stdout.log) |
| 课程自动化 | 通过 | [exit-code.txt](../../../runs/W21/P001/20261230T014934Z-contract.mNGmCR/exit-code.txt) · [argv.sh](../../../runs/W21/P001/20261230T014934Z-contract.mNGmCR/argv.sh) · [stdout.log](../../../runs/W21/P001/20261230T014934Z-contract.mNGmCR/stdout.log) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P001 官方 CPU SIH 四旋翼发布 3 条实测姿态。独立测试确认初始未解锁，内置 mathlib 9 项通过。
