# W43 P081 逐仓验收

提交 `8cdb812846e0f60b09424dcf9f2ce4cc9c12d99f`。 [上游仓库](https://github.com/github/github-mcp-server)

案例环境为 本地服务。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W43/P081/checkout.json) |
| 环境 | 通过 | [exit-code.txt](../../../runs/W43/P081/20261230T021445Z-env.rN1E2A/exit-code.txt) · [argv.sh](../../../runs/W43/P081/20261230T021445Z-env.rN1E2A/argv.sh) · [binaries.sha256](../../../runs/W43/P081/20261230T021445Z-env.rN1E2A/binaries.sha256) |
| 源码分析 | 通过 | [source.md](../../../projects/W43/P081/source.md) |
| 官方案例 | 通过 | [exit-code.txt](../../../runs/W43/P081/20261230T022721Z-official.0t08Ib/exit-code.txt) · [argv.sh](../../../runs/W43/P081/20261230T022721Z-official.0t08Ib/argv.sh) · [metrics.json](../../../runs/W43/P081/20261230T022721Z-official.0t08Ib/metrics.json) |
| 上游测试 | 通过 | [exit-code.txt](../../../runs/W43/P081/20261230T023109Z-upstream-test.xqDbsA/exit-code.txt) · [argv.sh](../../../runs/W43/P081/20261230T023109Z-upstream-test.xqDbsA/argv.sh) · [stdout.log](../../../runs/W43/P081/20261230T023109Z-upstream-test.xqDbsA/stdout.log) |
| 课程自动化 | 通过 | [exit-code.txt](../../../runs/W43/P081/20261230T023256Z-contract.9sEJA3/exit-code.txt) · [argv.sh](../../../runs/W43/P081/20261230T023256Z-contract.9sEJA3/argv.sh) · [metrics.json](../../../runs/W43/P081/20261230T023256Z-contract.9sEJA3/metrics.json) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P081 官方只读 issues 工具清单校验通过，原始缓存与缓冲 Go 测试通过。
