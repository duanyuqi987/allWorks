# W46 P094 逐仓验收

提交 `cd400c4d1364390b203de10fed508b63a067990b`。 [上游仓库](https://github.com/coollabsio/coolify)

案例环境为 本地服务。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W46/P094/checkout.json) |
| 环境 | 通过 | [exit-code.txt](../../../runs/W46/P094/20261230T055931Z-env.OtO8D1/exit-code.txt) · [argv.sh](../../../runs/W46/P094/20261230T055931Z-env.OtO8D1/argv.sh) · [stdout.log](../../../runs/W46/P094/20261230T055931Z-env.OtO8D1/stdout.log) |
| 源码分析 | 通过 | [source.md](../../../projects/W46/P094/source.md) |
| 官方案例 | 受阻 | [exit-code.txt](../../../runs/W46/P094/20261230T055912Z-official.N7XjzU/exit-code.txt) · [argv.sh](../../../runs/W46/P094/20261230T055912Z-official.N7XjzU/argv.sh) · [metrics.json](../../../runs/W46/P094/20261230T055912Z-official.N7XjzU/metrics.json) |
| 上游测试 | 通过 | [exit-code.txt](../../../runs/W46/P094/20261230T060038Z-upstream-test.ZP3vSR/exit-code.txt) · [argv.sh](../../../runs/W46/P094/20261230T060038Z-upstream-test.ZP3vSR/argv.sh) · [stdout.log](../../../runs/W46/P094/20261230T060038Z-upstream-test.ZP3vSR/stdout.log) |
| 课程自动化 | 通过 | [exit-code.txt](../../../runs/W46/P094/20261230T055930Z-contract.4nPxKw/exit-code.txt) · [argv.sh](../../../runs/W46/P094/20261230T055930Z-contract.4nPxKw/argv.sh) · [metrics.json](../../../runs/W46/P094/20261230T055930Z-contract.4nPxKw/metrics.json) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P094 发行镜像隔离启动通过，健康接口和 Reverb 均为 HTTP 200，PostgreSQL 记录 535 项迁移，无令牌版本请求返回 HTTP 401。两个上游文件共通过 26 项测试、34 条断言。
- P094 官方首个应用的部署、代理访问与回滚待获授权的独立测试虚拟机。
