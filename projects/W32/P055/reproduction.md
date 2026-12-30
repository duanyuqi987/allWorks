# P055 Ollama 环境和复现

Ubuntu 22.04、Go 1.26.12、CMake 原生 CPU 构建。上游发布容器的 3.36 GB 压缩层下载超时。改由固定标签和其明确声明的 llama.cpp 版本构建，在隔离依赖副本应用上游随仓补丁。按 CMake 参数明确写入版本号 0.40.26。[构建输入校验](../../../runs/W32/P055/20261230T030059Z-env.a9U12f/inputs.sha256)

沿官方 Modelfile 导入 [P056](../../W32/P056/reproduction.md) 已锁定的 Qwen 0.8B GGUF。真实 Ollama CPU 服务在独立回环网络处理 `/api/chat`。合成算术输入得到 `7`，收到 2 帧 JSON，最后一帧 `done=true`。上下文设置 1024，实际导入模型摘要为 `b0cb9fe2287c29740ff834780a2da911276a708d8d03fa11b76468ddc2466492`。独立回归证实未装入模型返回 404、冷启动 10 ms 客户端读取时限触发。Go `api` 包原版测试通过，日志有 236 条测试和子测试通过记录。[官方聊天接口](https://docs.ollama.com/api/chat)

```bash
bash projects/W32/P055/verify.sh official
bash projects/W32/P055/verify.sh upstream-test
bash projects/W32/P055/verify.sh contract
```

## 本次验收证据

| 阶段 | 命令 | 输出 | 退出码 |
| --- | --- | --- | --- |
| 环境 | [命令](../../../runs/W32/P055/20261230T060152Z-env.3ftaiZ/argv.sh) | [输出](../../../runs/W32/P055/20261230T060152Z-env.3ftaiZ/binaries.sha256) | [退出码](../../../runs/W32/P055/20261230T060152Z-env.3ftaiZ/exit-code.txt) |
| 官方案例 | [命令](../../../runs/W32/P055/20261230T060510Z-official.gqCQP1/argv.sh) | [输出](../../../runs/W32/P055/20261230T060510Z-official.gqCQP1/metrics.json) | [退出码](../../../runs/W32/P055/20261230T060510Z-official.gqCQP1/exit-code.txt) |
| 上游测试 | [命令](../../../runs/W32/P055/20261230T060152Z-upstream-test.OPdC5V/argv.sh) | [输出](../../../runs/W32/P055/20261230T060152Z-upstream-test.OPdC5V/stdout.log) | [退出码](../../../runs/W32/P055/20261230T060152Z-upstream-test.OPdC5V/exit-code.txt) |
| 课程断言 | [命令](../../../runs/W32/P055/20261230T060512Z-contract.HHw1qO/argv.sh) | [输出](../../../runs/W32/P055/20261230T060512Z-contract.HHw1qO/metrics.json) | [退出码](../../../runs/W32/P055/20261230T060512Z-contract.HHw1qO/exit-code.txt) |
