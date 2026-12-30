# W39 P071 逐仓验收

提交 `ae5bf8403c68688cd2893b5890d32d4dda7cfb19`。 [上游仓库](https://github.com/unclecode/crawl4ai)

案例环境为 本地服务。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W39/P071/checkout.json) |
| 环境 | 通过 | [exit-code.txt](../../../runs/W39/P071/20261230T024337Z-env.1mCQ3S/exit-code.txt) · [argv.sh](../../../runs/W39/P071/20261230T024337Z-env.1mCQ3S/argv.sh) · [python.txt](../../../runs/W39/P071/20261230T024337Z-env.1mCQ3S/python.txt) |
| 源码分析 | 通过 | [source.md](../../../projects/W39/P071/source.md) |
| 官方案例 | 通过 | [exit-code.txt](../../../runs/W39/P071/20261230T024900Z-official.w9rIVd/exit-code.txt) · [argv.sh](../../../runs/W39/P071/20261230T024900Z-official.w9rIVd/argv.sh) · [metrics.json](../../../runs/W39/P071/20261230T024900Z-official.w9rIVd/metrics.json) |
| 上游测试 | 通过 | [exit-code.txt](../../../runs/W39/P071/20261230T024648Z-upstream-test.8JGlZ4/exit-code.txt) · [argv.sh](../../../runs/W39/P071/20261230T024648Z-upstream-test.8JGlZ4/argv.sh) · [stdout.log](../../../runs/W39/P071/20261230T024648Z-upstream-test.8JGlZ4/stdout.log) |
| 课程自动化 | 通过 | [exit-code.txt](../../../runs/W39/P071/20261230T024903Z-contract.yMco7P/exit-code.txt) · [argv.sh](../../../runs/W39/P071/20261230T024903Z-contract.yMco7P/argv.sh) · [metrics.json](../../../runs/W39/P071/20261230T024903Z-contract.yMco7P/metrics.json) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P071 真浏览器从本地 JavaScript 页面提取 1 条结构化记录，缺页 HTTP 404，11 项上游通过。
