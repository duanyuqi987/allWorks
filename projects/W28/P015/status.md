# W28 P015 逐仓验收

提交 `23a8d5a191711dd65633df689bd00f55d4dea8f9`。 [上游仓库](https://github.com/ZJU-FAST-Lab/ego-planner-swarm)

案例环境为 仿真。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W28/P015/checkout.json) |
| 环境 | 通过 | [exit-code.txt](../../../runs/W28/P015/20261230T015509Z-env.lPFdXD/exit-code.txt) · [argv.sh](../../../runs/W28/P015/20261230T015509Z-env.lPFdXD/argv.sh) · [stdout.log](../../../runs/W28/P015/20261230T015509Z-env.lPFdXD/stdout.log) · [stderr.log](../../../runs/W28/P015/20261230T015509Z-env.lPFdXD/stderr.log) |
| 源码分析 | 通过 | [source.md](../../../projects/W28/P015/source.md) |
| 官方案例 | 通过 | [exit-code.txt](../../../runs/W28/P015/20261230T020240Z-official.cDYoe2/exit-code.txt) · [argv.sh](../../../runs/W28/P015/20261230T020240Z-official.cDYoe2/argv.sh) · [stdout.log](../../../runs/W28/P015/20261230T020240Z-official.cDYoe2/stdout.log) · [exit-code.txt](../../../runs/W28/P015/20261230T060243Z-official.a1SKS8/exit-code.txt) · [argv.sh](../../../runs/W28/P015/20261230T060243Z-official.a1SKS8/argv.sh) · [metrics.json](../../../runs/W28/P015/20261230T060243Z-official.a1SKS8/metrics.json) |
| 上游测试 | 失败 | [exit-code.txt](../../../runs/W28/P015/20261230T020100Z-upstream-test.MWipi3/exit-code.txt) · [argv.sh](../../../runs/W28/P015/20261230T020100Z-upstream-test.MWipi3/argv.sh) · [stdout.log](../../../runs/W28/P015/20261230T020100Z-upstream-test.MWipi3/stdout.log) |
| 课程自动化 | 通过 | [exit-code.txt](../../../runs/W28/P015/20261230T020242Z-contract.pbsLTp/exit-code.txt) · [argv.sh](../../../runs/W28/P015/20261230T020242Z-contract.pbsLTp/argv.sh) · [stdout.log](../../../runs/W28/P015/20261230T020242Z-contract.pbsLTp/stdout.log) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P015 官方十机软件仿真实测 442 条共享样条，各车均移动。十机采样最小距离 0.792 m。上游静态检查仍有 313 项失败。
- P015 ROS 2 分支上游 ament 的 flake8、lint_cmake、uncrustify 检查有 313 项失败。
