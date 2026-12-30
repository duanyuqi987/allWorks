# W38 P070 逐仓验收

提交 `dc89231329ee47833ef13ef96e6f4bf87066a900`。 [上游仓库](https://github.com/firecrawl/firecrawl)

案例环境为 本地服务。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W38/P070/checkout.json) |
| 环境 | 通过 | [exit-code.txt](../../../runs/W38/P070/20261230T022653Z-env.JCI0Qc/exit-code.txt) · [argv.sh](../../../runs/W38/P070/20261230T022653Z-env.JCI0Qc/argv.sh) · [stderr.log](../../../runs/W38/P070/20261230T022653Z-env.JCI0Qc/stderr.log) · [exit-code.txt](../../../runs/W38/P070/20261230T022653Z-env.2yHpF2/exit-code.txt) · [argv.sh](../../../runs/W38/P070/20261230T022653Z-env.2yHpF2/argv.sh) · [stdout.log](../../../runs/W38/P070/20261230T022653Z-env.2yHpF2/stdout.log) · [stderr.log](../../../runs/W38/P070/20261230T022653Z-env.2yHpF2/stderr.log) · [exit-code.txt](../../../runs/W38/P070/20261230T023316Z-env.GL74Hb/exit-code.txt) · [argv.sh](../../../runs/W38/P070/20261230T023316Z-env.GL74Hb/argv.sh) · [stdout.log](../../../runs/W38/P070/20261230T023316Z-env.GL74Hb/stdout.log) |
| 源码分析 | 通过 | [source.md](../../../projects/W38/P070/source.md) |
| 官方案例 | 通过 | [exit-code.txt](../../../runs/W38/P070/20261230T023407Z-official.Jc6aEx/exit-code.txt) · [argv.sh](../../../runs/W38/P070/20261230T023407Z-official.Jc6aEx/argv.sh) · [stdout.log](../../../runs/W38/P070/20261230T023407Z-official.Jc6aEx/stdout.log) · [exit-code.txt](../../../runs/W38/P070/20261230T023316Z-official.P3UehA/exit-code.txt) · [argv.sh](../../../runs/W38/P070/20261230T023316Z-official.P3UehA/argv.sh) · [stdout.log](../../../runs/W38/P070/20261230T023316Z-official.P3UehA/stdout.log) |
| 上游测试 | 通过 | [exit-code.txt](../../../runs/W38/P070/20261230T023448Z-upstream-test.PSo2FV/exit-code.txt) · [argv.sh](../../../runs/W38/P070/20261230T023448Z-upstream-test.PSo2FV/argv.sh) · [stdout.log](../../../runs/W38/P070/20261230T023448Z-upstream-test.PSo2FV/stdout.log) · [stderr.log](../../../runs/W38/P070/20261230T023448Z-upstream-test.PSo2FV/stderr.log) · [exit-code.txt](../../../runs/W38/P070/20261230T022844Z-upstream-test.EH6gzy/exit-code.txt) · [argv.sh](../../../runs/W38/P070/20261230T022844Z-upstream-test.EH6gzy/argv.sh) · [stdout.log](../../../runs/W38/P070/20261230T022844Z-upstream-test.EH6gzy/stdout.log) · [stderr.log](../../../runs/W38/P070/20261230T022844Z-upstream-test.EH6gzy/stderr.log) |
| 课程自动化 | 通过 | [exit-code.txt](../../../runs/W38/P070/20261230T023317Z-contract.w3F015/exit-code.txt) · [argv.sh](../../../runs/W38/P070/20261230T023317Z-contract.w3F015/argv.sh) · [stdout.log](../../../runs/W38/P070/20261230T023317Z-contract.w3F015/stdout.log) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P070 固定提交自建 API 与 Redis、RabbitMQ、NuQ PostgreSQL 在专用网内通过官方 v2 抓取，回传 67 字符 Markdown；Chromium 独立抓取 293 字符 HTML；API 核心 1808 项、浏览器 6 项通过，缺 URL 400。
