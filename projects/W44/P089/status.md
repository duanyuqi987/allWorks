# W44 P089 逐仓验收

提交 `15b41af8dd509410adedaa17012ab16168fdcf3a`。 [上游仓库](https://github.com/promptfoo/promptfoo)

案例环境为 CPU。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W44/P089/checkout.json) |
| 环境 | 通过 | [exit-code.txt](../../../runs/W44/P089/20261230T025159Z-env.KjbfZ4/exit-code.txt) · [argv.sh](../../../runs/W44/P089/20261230T025159Z-env.KjbfZ4/argv.sh) · [stdout.log](../../../runs/W44/P089/20261230T025159Z-env.KjbfZ4/stdout.log) |
| 源码分析 | 通过 | [source.md](../../../projects/W44/P089/source.md) |
| 官方案例 | 通过 | [exit-code.txt](../../../runs/W44/P089/20261230T025703Z-official.jn08Zh/exit-code.txt) · [argv.sh](../../../runs/W44/P089/20261230T025703Z-official.jn08Zh/argv.sh) · [metrics.json](../../../runs/W44/P089/20261230T025703Z-official.jn08Zh/metrics.json) |
| 上游测试 | 通过 | [exit-code.txt](../../../runs/W44/P089/20261230T025713Z-upstream-test.Faizcz/exit-code.txt) · [argv.sh](../../../runs/W44/P089/20261230T025713Z-upstream-test.Faizcz/argv.sh) · [stdout.log](../../../runs/W44/P089/20261230T025713Z-upstream-test.Faizcz/stdout.log) |
| 课程自动化 | 通过 | [exit-code.txt](../../../runs/W44/P089/20261230T025707Z-contract.9EqPuM/exit-code.txt) · [argv.sh](../../../runs/W44/P089/20261230T025707Z-contract.9EqPuM/argv.sh) · [metrics.json](../../../runs/W44/P089/20261230T025707Z-contract.9EqPuM/metrics.json) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P089 官方 Echo 准确通过 contains 测试，课程 1 通过、1 预期失败，CLI 100，原始断言和 CSV 测试通过。
