# W13 P018 逐仓验收

提交 `c2ff1f113b711af15cf85e6fcec1de00c304a6e4`。 [上游仓库](https://github.com/google-deepmind/mujoco_playground)

案例环境为 仿真。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W13/P018/checkout.json) |
| 环境 | 通过 | [exit-code.txt](../../../runs/W13/P018/20261229T100859Z-env.fEQQEM/exit-code.txt) |
| 源码分析 | 通过 | [source.md](../../../projects/W13/P018/source.md) |
| 官方案例 | 通过 | [exit-code.txt](../../../runs/W13/P018/20261229T101537Z-official.g2aiZA/exit-code.txt) · [argv.sh](../../../runs/W13/P018/20261229T101537Z-official.g2aiZA/argv.sh) · [stdout.log](../../../runs/W13/P018/20261229T101537Z-official.g2aiZA/stdout.log) · [stderr.log](../../../runs/W13/P018/20261229T101537Z-official.g2aiZA/stderr.log) · [metrics.json](../../../runs/W13/P018/20261229T101537Z-official.g2aiZA/metrics.json) |
| 上游测试 | 通过 | [exit-code.txt](../../../runs/W13/P018/20261229T101550Z-upstream-test.QXLYpv/exit-code.txt) · [argv.sh](../../../runs/W13/P018/20261229T101550Z-upstream-test.QXLYpv/argv.sh) |
| 课程自动化 | 通过 | [exit-code.txt](../../../runs/W13/P018/20261229T101605Z-contract.EFtcYw/exit-code.txt) · [argv.sh](../../../runs/W13/P018/20261229T101605Z-contract.EFtcYw/argv.sh) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P018 官方 SO101PickCube 在 CPU 短程推进 8 步；动作 1×6，控制步长 20 ms、物理步长 5 ms；上游 21 项和课程 2 项通过。
