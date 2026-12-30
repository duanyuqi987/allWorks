# W44 P091 逐仓验收

提交 `a8220bc4af7439f55cf77a271ad4b1151f0374c3`。 [上游仓库](https://github.com/openai/openai-guardrails-python)

案例环境为 CPU。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W44/P091/checkout.json) |
| 环境 | 通过 | [exit-code.txt](../../../runs/W44/P091/20261230T020101Z-env.3a05fm/exit-code.txt) · [argv.sh](../../../runs/W44/P091/20261230T020101Z-env.3a05fm/argv.sh) · [python.txt](../../../runs/W44/P091/20261230T020101Z-env.3a05fm/python.txt) |
| 源码分析 | 通过 | [source.md](../../../projects/W44/P091/source.md) |
| 官方案例 | 通过 | [exit-code.txt](../../../runs/W44/P091/20261230T021012Z-official.4QzfXg/exit-code.txt) · [argv.sh](../../../runs/W44/P091/20261230T021012Z-official.4QzfXg/argv.sh) · [metrics.json](../../../runs/W44/P091/20261230T021012Z-official.4QzfXg/metrics.json) |
| 上游测试 | 通过 | [exit-code.txt](../../../runs/W44/P091/20261230T021208Z-upstream-test.pz35fV/exit-code.txt) · [argv.sh](../../../runs/W44/P091/20261230T021208Z-upstream-test.pz35fV/argv.sh) · [stdout.log](../../../runs/W44/P091/20261230T021208Z-upstream-test.pz35fV/stdout.log) |
| 课程自动化 | 通过 | [exit-code.txt](../../../runs/W44/P091/20261230T021014Z-contract.0c6jt9/exit-code.txt) · [argv.sh](../../../runs/W44/P091/20261230T021014Z-contract.0c6jt9/argv.sh) · [metrics.json](../../../runs/W44/P091/20261230T021014Z-contract.0c6jt9/metrics.json) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P091 配置的保留词可靠触发，普通文本放行。上游规则测试 23 项通过。
