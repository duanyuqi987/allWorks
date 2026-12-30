# W44 P090 逐仓验收

提交 `5f6ec56cfa6f8c67648d863582c7ae2f206d5c1c`。 [上游仓库](https://github.com/gitleaks/gitleaks)

案例环境为 CPU。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W44/P090/checkout.json) |
| 环境 | 通过 | [exit-code.txt](../../../runs/W44/P090/20261229T102622Z-build.nx3Wws/exit-code.txt) · [binaries.sha256](../../../runs/W44/P090/20261229T102622Z-build.nx3Wws/binaries.sha256) |
| 源码分析 | 通过 | [source.md](../../../projects/W44/P090/source.md) |
| 官方案例 | 通过 | [exit-code.txt](../../../runs/W44/P090/20261229T102753Z-official.7jJYJa/exit-code.txt) · [argv.sh](../../../runs/W44/P090/20261229T102753Z-official.7jJYJa/argv.sh) · [stdout.log](../../../runs/W44/P090/20261229T102753Z-official.7jJYJa/stdout.log) |
| 上游测试 | 通过 | [exit-code.txt](../../../runs/W44/P090/20261229T102817Z-upstream-test.ILejId/exit-code.txt) · [argv.sh](../../../runs/W44/P090/20261229T102817Z-upstream-test.ILejId/argv.sh) · [stdout.log](../../../runs/W44/P090/20261229T102817Z-upstream-test.ILejId/stdout.log) |
| 课程自动化 | 通过 | [exit-code.txt](../../../runs/W44/P090/20261229T102753Z-contract.vwXUIs/exit-code.txt) · [argv.sh](../../../runs/W44/P090/20261229T102753Z-contract.vwXUIs/argv.sh) · [stdout.log](../../../runs/W44/P090/20261229T102753Z-contract.vwXUIs/stdout.log) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P090 官方扫描入口检测到 1 条合成标记并完成脱敏，空对照 0 条。上游 2 组测试通过。
