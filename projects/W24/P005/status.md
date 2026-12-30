# W24 P005 逐仓验收

提交 `b8654829626bff67e492cd948ae27aa0303d5660`。 [上游仓库](https://github.com/bitcraze/crazyflie-firmware)

案例环境为 仿真。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W24/P005/checkout.json) |
| 环境 | 通过 | [exit-code.txt](../../../runs/W24/P005/20261230T014932Z-env.5JIuVV/exit-code.txt) · [argv.sh](../../../runs/W24/P005/20261230T014932Z-env.5JIuVV/argv.sh) · [stdout.log](../../../runs/W24/P005/20261230T014932Z-env.5JIuVV/stdout.log) · [stderr.log](../../../runs/W24/P005/20261230T014932Z-env.5JIuVV/stderr.log) |
| 源码分析 | 通过 | [source.md](../../../projects/W24/P005/source.md) |
| 官方案例 | 通过 | [exit-code.txt](../../../runs/W24/P005/20261230T015244Z-official.dZSOK8/exit-code.txt) · [argv.sh](../../../runs/W24/P005/20261230T015244Z-official.dZSOK8/argv.sh) · [stdout.log](../../../runs/W24/P005/20261230T015244Z-official.dZSOK8/stdout.log) |
| 上游测试 | 通过 | [exit-code.txt](../../../runs/W24/P005/20261230T015042Z-upstream-test.FS4DNS/exit-code.txt) · [argv.sh](../../../runs/W24/P005/20261230T015042Z-upstream-test.FS4DNS/argv.sh) · [stdout.log](../../../runs/W24/P005/20261230T015042Z-upstream-test.FS4DNS/stdout.log) |
| 课程自动化 | 通过 | [exit-code.txt](../../../runs/W24/P005/20261230T015244Z-contract.9p5fnF/exit-code.txt) · [argv.sh](../../../runs/W24/P005/20261230T015244Z-contract.9p5fnF/argv.sh) · [stdout.log](../../../runs/W24/P005/20261230T015244Z-contract.9p5fnF/stdout.log) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P005 Crazyflie 官方主机绑定完成两秒 1 m 的四旋翼轨迹求值，重复请求被拒绝。绑定原版 23 项测试通过。
