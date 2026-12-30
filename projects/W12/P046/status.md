# W12 P046 逐仓验收

提交 `d9af94e189bb6b66ace541aed1c9898f058a6cf1`。 [上游仓库](https://github.com/introlab/rtabmap)

案例环境为 CPU。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W12/P046/checkout.json) |
| 环境 | 通过 | [exit-code.txt](../../../runs/W12/P046/20261229T101711Z-build.vQVNO9/exit-code.txt) |
| 源码分析 | 通过 | [source.md](../../../projects/W12/P046/source.md) |
| 官方案例 | 通过 | [exit-code.txt](../../../runs/W12/P046/20261229T101555Z-official.bASY1A/exit-code.txt) · [argv.sh](../../../runs/W12/P046/20261229T101555Z-official.bASY1A/argv.sh) · [stdout.log](../../../runs/W12/P046/20261229T101555Z-official.bASY1A/stdout.log) · [inputs.sha256](../../../runs/W12/P046/20261229T101555Z-official.bASY1A/inputs.sha256) |
| 上游测试 | 通过 | [exit-code.txt](../../../runs/W12/P046/20261229T101859Z-upstream-test.HYKU8I/exit-code.txt) · [argv.sh](../../../runs/W12/P046/20261229T101859Z-upstream-test.HYKU8I/argv.sh) |
| 课程自动化 | 通过 | [exit-code.txt](../../../runs/W12/P046/20261229T101950Z-contract.Y7JpAP/exit-code.txt) · [argv.sh](../../../runs/W12/P046/20261229T101950Z-contract.Y7JpAP/argv.sh) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P046 官方立体数据库重放得到 37 个节点和 2 次全局回环；SQLite 完整性通过，上游 91 项通过、6 项 g2o 相关跳过。
