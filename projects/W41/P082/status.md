# W41 P082 逐仓验收

提交 `c346d22d73bc821517a840f84d72c9a451fe1fc3`。 [上游仓库](https://github.com/getzep/graphiti)

案例环境为 本地服务。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W41/P082/checkout.json) |
| 环境 | 通过 | [exit-code.txt](../../../runs/W41/P082/20261230T021012Z-env.l6mZNd/exit-code.txt) · [argv.sh](../../../runs/W41/P082/20261230T021012Z-env.l6mZNd/argv.sh) · [python.txt](../../../runs/W41/P082/20261230T021012Z-env.l6mZNd/python.txt) |
| 源码分析 | 通过 | [source.md](../../../projects/W41/P082/source.md) |
| 官方案例 | 通过 | [exit-code.txt](../../../runs/W41/P082/20261230T024817Z-official.z4dkyO/exit-code.txt) · [argv.sh](../../../runs/W41/P082/20261230T024817Z-official.z4dkyO/argv.sh) · [metrics.json](../../../runs/W41/P082/20261230T024817Z-official.z4dkyO/metrics.json) |
| 上游测试 | 通过 | [exit-code.txt](../../../runs/W41/P082/20261230T024016Z-upstream-test.yyfUfR/exit-code.txt) · [argv.sh](../../../runs/W41/P082/20261230T024016Z-upstream-test.yyfUfR/argv.sh) · [stdout.log](../../../runs/W41/P082/20261230T024016Z-upstream-test.yyfUfR/stdout.log) |
| 课程自动化 | 通过 | [exit-code.txt](../../../runs/W41/P082/20261230T024819Z-contract.RkfNXl/exit-code.txt) · [argv.sh](../../../runs/W41/P082/20261230T024819Z-contract.RkfNXl/argv.sh) · [metrics.json](../../../runs/W41/P082/20261230T024819Z-contract.RkfNXl/metrics.json) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P082 真实 FalkorDB 显式三元组写入和分组检索，当前 1 条、未知分组 0 条。37 测试通过、9 跳过。
