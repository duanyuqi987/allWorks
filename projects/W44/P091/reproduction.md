# P091 OpenAI Guardrails 环境和复现

使用 Ubuntu 22.04、Python 3.10 独立环境，安装固定源码并记录依赖冻结清单。官方 SDK 配置和异步运行入口用于一个本地文本规则示例，测试网络命名空间未开放外网。课程夹具包含普通句子和自定义保留字 `RESERVED`，输出分别为放行和触发。上游关键字测试 23 项通过，课程回归独立复跑通过。

```bash
bash projects/W44/P091/verify.sh official
bash projects/W44/P091/verify.sh upstream-test
bash projects/W44/P091/verify.sh contract
```

最初复跑发现当前提交的严格检查会抛出带结果的触发异常，验证脚本按 SDK 的实际接口断言。完整范围为本地关键字检查。云模型驱动的检查不在这次用例中。

## 本次验收证据

| 阶段 | 命令 | 输出 | 退出码 |
| --- | --- | --- | --- |
| 环境 | [命令](../../../runs/W44/P091/20261230T020101Z-env.3a05fm/argv.sh) | [输出](../../../runs/W44/P091/20261230T020101Z-env.3a05fm/python.txt) | [退出码](../../../runs/W44/P091/20261230T020101Z-env.3a05fm/exit-code.txt) |
| 官方案例 | [命令](../../../runs/W44/P091/20261230T021012Z-official.4QzfXg/argv.sh) | [输出](../../../runs/W44/P091/20261230T021012Z-official.4QzfXg/metrics.json) | [退出码](../../../runs/W44/P091/20261230T021012Z-official.4QzfXg/exit-code.txt) |
| 上游测试 | [命令](../../../runs/W44/P091/20261230T021208Z-upstream-test.pz35fV/argv.sh) | [输出](../../../runs/W44/P091/20261230T021208Z-upstream-test.pz35fV/stdout.log) | [退出码](../../../runs/W44/P091/20261230T021208Z-upstream-test.pz35fV/exit-code.txt) |
| 课程断言 | [命令](../../../runs/W44/P091/20261230T021014Z-contract.0c6jt9/argv.sh) | [输出](../../../runs/W44/P091/20261230T021014Z-contract.0c6jt9/metrics.json) | [退出码](../../../runs/W44/P091/20261230T021014Z-contract.0c6jt9/exit-code.txt) |
