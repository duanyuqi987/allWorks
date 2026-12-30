# W27 P012 逐仓验收

提交 `d647e1b67d7504efd186896ecce9e99574dbd916`。 [上游仓库](https://github.com/learnsyslab/gym-pybullet-drones)

案例环境为 仿真。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W27/P012/checkout.json) |
| 环境 | 通过 | [exit-code.txt](../../../runs/W27/P012/20261229T101412Z-env.zI13N2/exit-code.txt) |
| 源码分析 | 通过 | [source.md](../../../projects/W27/P012/source.md) |
| 官方案例 | 通过 | [exit-code.txt](../../../runs/W27/P012/20261229T101735Z-official.AEKYvX/exit-code.txt) · [argv.sh](../../../runs/W27/P012/20261229T101735Z-official.AEKYvX/argv.sh) · [stdout.log](../../../runs/W27/P012/20261229T101735Z-official.AEKYvX/stdout.log) · [stderr.log](../../../runs/W27/P012/20261229T101735Z-official.AEKYvX/stderr.log) |
| 上游测试 | 通过 | [exit-code.txt](../../../runs/W27/P012/20261229T101735Z-upstream-test.DvhqBj/exit-code.txt) · [argv.sh](../../../runs/W27/P012/20261229T101735Z-upstream-test.DvhqBj/argv.sh) |
| 课程自动化 | 通过 | [exit-code.txt](../../../runs/W27/P012/20261229T101859Z-contract.yW8Uqv/exit-code.txt) · [argv.sh](../../../runs/W27/P012/20261229T101859Z-contract.yW8Uqv/argv.sh) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P012 官方单机 PID 例无界面推进 192 控制帧、4 秒，终点跟踪误差约 0.09369 m；上游 14 项通过。
