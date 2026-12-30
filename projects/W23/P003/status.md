# W23 P003 逐仓验收

提交 `bd0a31fe2c9b3d4e1ee1aed291ba9da4394c2c13`。 [上游仓库](https://github.com/betaflight/betaflight)

案例环境为 仿真。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W23/P003/checkout.json) |
| 环境 | 通过 | [exit-code.txt](../../../runs/W23/P003/20261230T013614Z-env.hD82ZS/exit-code.txt) · [argv.sh](../../../runs/W23/P003/20261230T013614Z-env.hD82ZS/argv.sh) · [stdout.log](../../../runs/W23/P003/20261230T013614Z-env.hD82ZS/stdout.log) · [stderr.log](../../../runs/W23/P003/20261230T013614Z-env.hD82ZS/stderr.log) · [exit-code.txt](../../../runs/W23/P003/20261230T014054Z-env.0uawvM/exit-code.txt) · [argv.sh](../../../runs/W23/P003/20261230T014054Z-env.0uawvM/argv.sh) · [stdout.log](../../../runs/W23/P003/20261230T014054Z-env.0uawvM/stdout.log) |
| 源码分析 | 通过 | [source.md](../../../projects/W23/P003/source.md) |
| 官方案例 | 通过 | [exit-code.txt](../../../runs/W23/P003/20261230T013708Z-official.tKwzHz/exit-code.txt) · [argv.sh](../../../runs/W23/P003/20261230T013708Z-official.tKwzHz/argv.sh) · [stdout.log](../../../runs/W23/P003/20261230T013708Z-official.tKwzHz/stdout.log) |
| 上游测试 | 通过 | [exit-code.txt](../../../runs/W23/P003/20261230T014330Z-upstream-test.RmiznR/exit-code.txt) · [argv.sh](../../../runs/W23/P003/20261230T014330Z-upstream-test.RmiznR/argv.sh) · [stdout.log](../../../runs/W23/P003/20261230T014330Z-upstream-test.RmiznR/stdout.log) · [stderr.log](../../../runs/W23/P003/20261230T014330Z-upstream-test.RmiznR/stderr.log) |
| 课程自动化 | 通过 | [exit-code.txt](../../../runs/W23/P003/20261230T013859Z-contract.XisDV3/exit-code.txt) · [argv.sh](../../../runs/W23/P003/20261230T013859Z-contract.XisDV3/argv.sh) · [stdout.log](../../../runs/W23/P003/20261230T013859Z-contract.XisDV3/stdout.log) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P003 原版 SITL 的 baseline 与断开合成 RC 数据的 rx_disable 通过。上游 make test 退出 0，GoogleTest 汇总 2608 项通过。
