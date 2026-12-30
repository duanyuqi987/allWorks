# P086 Qdrant 环境和复现

Ubuntu 22.04 运行官方 Qdrant 1.21.0 镜像内的二进制，OCI 摘要为 `sha256:2cbc4543e574deb7df55e41eea0acfe577765ed5c3eebd850e9b6000466aeb23`。采用同版 REST 快速入门的建集合、写向量、最近邻查询步骤，使用自有两条二维夹具。普通查询排序为 `[1, 2]`，载荷筛选仅返回 `[2]`，错误维数返回 HTTP 400。启动和复跑均在独立回环网络与新目录中完成。[官方快速入门](https://qdrant.tech/documentation/quickstart/)

初次运行的客户端时限太短，服务日志显示建集合实际用时 23.53 秒。复跑限制工作线程和默认分段数，客户端设为 45 秒。上游脚本的一处可选数组展开在未传头部时生成空参数，复跑通过环境变量提供了普通课程请求头，保留原脚本并启用 `pipefail`。

```bash
bash projects/W40/P086/verify.sh official
bash projects/W40/P086/verify.sh upstream-test
bash projects/W40/P086/verify.sh contract
```

## 本次验收证据

| 阶段 | 命令 | 输出 | 退出码 |
| --- | --- | --- | --- |
| 环境 | [命令](../../../runs/W40/P086/20261230T020841Z-env.y4tL5D/argv.sh) | [输出](../../../runs/W40/P086/20261230T020841Z-env.y4tL5D/binaries.sha256) | [退出码](../../../runs/W40/P086/20261230T020841Z-env.y4tL5D/exit-code.txt) |
| 官方案例 | [命令](../../../runs/W40/P086/20261230T023129Z-official.WnJQT7/argv.sh) | [输出](../../../runs/W40/P086/20261230T023129Z-official.WnJQT7/metrics.json) | [退出码](../../../runs/W40/P086/20261230T023129Z-official.WnJQT7/exit-code.txt) |
| 上游测试 | [命令](../../../runs/W40/P086/20261230T023133Z-upstream-test.HdSDj5/argv.sh) | [输出](../../../runs/W40/P086/20261230T023133Z-upstream-test.HdSDj5/stdout.log) | [退出码](../../../runs/W40/P086/20261230T023133Z-upstream-test.HdSDj5/exit-code.txt) |
| 课程断言 | [命令](../../../runs/W40/P086/20261230T023159Z-contract.9SDIQp/argv.sh) | [输出](../../../runs/W40/P086/20261230T023159Z-contract.9SDIQp/metrics.json) | [退出码](../../../runs/W40/P086/20261230T023159Z-contract.9SDIQp/exit-code.txt) |
