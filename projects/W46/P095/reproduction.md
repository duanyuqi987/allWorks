# P095 Uptime Kuma 环境和复现

使用 Node.js 24、固定发行源码与 SQLite，在独立回环网络和临时数据目录启动官方服务。通过原生设置和 Socket.IO 事件创建测试账号、登录并注册 Push 监控。向官方 `/api/push/:pushToken` 调用一次有效心跳返回 HTTP 200，无效令牌返回 HTTP 404。独立实例重跑得到相同状态。上游条件求值和运算符测试 20 项通过。

```bash
bash projects/W46/P095/verify.sh official
bash projects/W46/P095/verify.sh upstream-test
bash projects/W46/P095/verify.sh contract
```

首次运行的处理取决于 `setup` 事件，此版本创建监控还要求传入 `conditions=[]`。已在验证脚本中显式等待并传入；每次运行产生独立数据库和一次性测试凭据。

## 本次验收证据

| 阶段 | 命令 | 输出 | 退出码 |
| --- | --- | --- | --- |
| 环境 | [命令](../../../runs/W46/P095/20261230T015643Z-env.rVdk07/argv.sh) | [输出](../../../runs/W46/P095/20261230T015643Z-env.rVdk07/stdout.log) | [退出码](../../../runs/W46/P095/20261230T015643Z-env.rVdk07/exit-code.txt) |
| 官方案例 | [命令](../../../runs/W46/P095/20261230T021312Z-official.8nGVmL/argv.sh) | [输出](../../../runs/W46/P095/20261230T021312Z-official.8nGVmL/metrics.json) | [退出码](../../../runs/W46/P095/20261230T021312Z-official.8nGVmL/exit-code.txt) |
| 上游测试 | [命令](../../../runs/W46/P095/20261230T021320Z-upstream-test.ipzRDL/argv.sh) | [输出](../../../runs/W46/P095/20261230T021320Z-upstream-test.ipzRDL/stdout.log) | [退出码](../../../runs/W46/P095/20261230T021320Z-upstream-test.ipzRDL/exit-code.txt) |
| 课程断言 | [命令](../../../runs/W46/P095/20261230T021320Z-contract.IXlq5U/argv.sh) | [输出](../../../runs/W46/P095/20261230T021320Z-contract.IXlq5U/metrics.json) | [退出码](../../../runs/W46/P095/20261230T021320Z-contract.IXlq5U/exit-code.txt) |
