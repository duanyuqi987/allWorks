# W37 P065 逐仓验收

提交 `dd0cc4e44a210ef5e286f5f2c62f54ac909bc502`。 [上游仓库](https://github.com/openai/openai-agents-python)

案例环境为 本地服务。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W37/P065/checkout.json) |
| 环境 | 通过 | [exit-code.txt](../../../runs/W37/P065/20261229T102356Z-env.w9APIy/exit-code.txt) |
| 源码分析 | 通过 | [source.md](../../../projects/W37/P065/source.md) |
| 官方案例 | 通过 | [exit-code.txt](../../../runs/W37/P065/20261229T102149Z-official.l2MGcg/exit-code.txt) · [argv.sh](../../../runs/W37/P065/20261229T102149Z-official.l2MGcg/argv.sh) · [stderr.log](../../../runs/W37/P065/20261229T102149Z-official.l2MGcg/stderr.log) |
| 上游测试 | 通过 | [exit-code.txt](../../../runs/W37/P065/20261229T102358Z-upstream-test.NBEivU/exit-code.txt) · [argv.sh](../../../runs/W37/P065/20261229T102358Z-upstream-test.NBEivU/argv.sh) |
| 课程自动化 | 通过 | [exit-code.txt](../../../runs/W37/P065/20261229T102150Z-contract.m0Ldxw/exit-code.txt) · [argv.sh](../../../runs/W37/P065/20261229T102150Z-contract.m0Ldxw/argv.sh) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P065 官方 ScriptedModel 驱动真实 Runner 与工具，合法参数有回执，缺少字段不得执行工具。上游对应单测通过。
