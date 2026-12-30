# P081 GitHub MCP Server 环境和复现

官方 GitHub MCP Server 2.4.2 发行二进制在隔离网络以 `stdio --read-only --toolsets issues` 运行。占位令牌用于完成配置。本机协议客户端初始化、枚举工具，并验证只读查询 `list_issues` 存在、`add_issue_comment` 和 `issue_write` 未暴露。独立复跑结果一致，原始 Go `buffer` 和 `lockdown` 包合计 16 条通过记录。验证范围为接口和权限声明，远端 issue API 查询需要获准的真实账号与仓库。

```bash
bash projects/W43/P081/verify.sh official
bash projects/W43/P081/verify.sh upstream-test
bash projects/W43/P081/verify.sh contract
```

## 本次验收证据

| 阶段 | 命令 | 输出 | 退出码 |
| --- | --- | --- | --- |
| 环境 | [命令](../../../runs/W43/P081/20261230T021445Z-env.rN1E2A/argv.sh) | [输出](../../../runs/W43/P081/20261230T021445Z-env.rN1E2A/binaries.sha256) | [退出码](../../../runs/W43/P081/20261230T021445Z-env.rN1E2A/exit-code.txt) |
| 官方案例 | [命令](../../../runs/W43/P081/20261230T022721Z-official.0t08Ib/argv.sh) | [输出](../../../runs/W43/P081/20261230T022721Z-official.0t08Ib/metrics.json) | [退出码](../../../runs/W43/P081/20261230T022721Z-official.0t08Ib/exit-code.txt) |
| 上游测试 | [命令](../../../runs/W43/P081/20261230T023109Z-upstream-test.xqDbsA/argv.sh) | [输出](../../../runs/W43/P081/20261230T023109Z-upstream-test.xqDbsA/stdout.log) | [退出码](../../../runs/W43/P081/20261230T023109Z-upstream-test.xqDbsA/exit-code.txt) |
| 课程断言 | [命令](../../../runs/W43/P081/20261230T023256Z-contract.9sEJA3/argv.sh) | [输出](../../../runs/W43/P081/20261230T023256Z-contract.9sEJA3/metrics.json) | [退出码](../../../runs/W43/P081/20261230T023256Z-contract.9sEJA3/exit-code.txt) |
