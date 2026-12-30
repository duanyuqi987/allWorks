# W32 P055 逐仓验收

提交 `e26e8ad74e547a85e3c723c7410cee2ffe87cedf`。 [上游仓库](https://github.com/ollama/ollama)

案例环境为 本地服务。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W32/P055/checkout.json) |
| 环境 | 通过 | [exit-code.txt](../../../runs/W32/P055/20261230T060152Z-env.3ftaiZ/exit-code.txt) · [argv.sh](../../../runs/W32/P055/20261230T060152Z-env.3ftaiZ/argv.sh) · [binaries.sha256](../../../runs/W32/P055/20261230T060152Z-env.3ftaiZ/binaries.sha256) |
| 源码分析 | 通过 | [source.md](../../../projects/W32/P055/source.md) |
| 官方案例 | 通过 | [exit-code.txt](../../../runs/W32/P055/20261230T060510Z-official.gqCQP1/exit-code.txt) · [argv.sh](../../../runs/W32/P055/20261230T060510Z-official.gqCQP1/argv.sh) · [metrics.json](../../../runs/W32/P055/20261230T060510Z-official.gqCQP1/metrics.json) |
| 上游测试 | 通过 | [exit-code.txt](../../../runs/W32/P055/20261230T060152Z-upstream-test.OPdC5V/exit-code.txt) · [argv.sh](../../../runs/W32/P055/20261230T060152Z-upstream-test.OPdC5V/argv.sh) · [stdout.log](../../../runs/W32/P055/20261230T060152Z-upstream-test.OPdC5V/stdout.log) |
| 课程自动化 | 通过 | [exit-code.txt](../../../runs/W32/P055/20261230T060512Z-contract.HHw1qO/exit-code.txt) · [argv.sh](../../../runs/W32/P055/20261230T060512Z-contract.HHw1qO/argv.sh) · [metrics.json](../../../runs/W32/P055/20261230T060512Z-contract.HHw1qO/metrics.json) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P055 官方流式聊天 2 帧、正常结束，冷启动 10 ms 读取超时和不存在模型 404 通过，原始 Go API 测试通过。
