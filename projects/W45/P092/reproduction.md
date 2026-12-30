# P092 Temporal 环境和复现

Ubuntu 22.04 使用官方 Temporal CLI 1.11.0 内嵌服务器 1.33.0 和锁定 Python SDK。按照官方 `temporal server start-dev` 启动数据库为内存的独立实例，通过 Python workflow、worker、activity 执行三个场景。成功任务跑 1 次。一次临时异常后第 2 次成功。显式不可重试错误最终进入失败状态。CLI 的 JSON 输出保存执行列表，单独复跑验证三种状态。[官方开发服务命令](https://docs.temporal.io/cli/command-reference/server)

最初启用 SQLite 文件的启动试验未及时就绪，使用官方默认内存模式完成本用例。上游 `common/backoff` 用发行校验后的 Go 1.27.5 进行原样测试，通过 61 条测试与子测试记录。首次 Go 依赖下载超时，复跑完成同一包的原始测试。

```bash
bash projects/W45/P092/verify.sh official
bash projects/W45/P092/verify.sh contract
```

## 本次验收证据

| 阶段 | 命令 | 输出 | 退出码 |
| --- | --- | --- | --- |
| 环境 | [命令](../../../runs/W45/P092/20261230T020127Z-env.7HSOFM/argv.sh) | [输出](../../../runs/W45/P092/20261230T020127Z-env.7HSOFM/pip-freeze.txt) | [退出码](../../../runs/W45/P092/20261230T020127Z-env.7HSOFM/exit-code.txt) |
| 官方案例 | [命令](../../../runs/W45/P092/20261230T021012Z-official.QqmI4w/argv.sh) | [输出](../../../runs/W45/P092/20261230T021012Z-official.QqmI4w/metrics.json) | [退出码](../../../runs/W45/P092/20261230T021012Z-official.QqmI4w/exit-code.txt) |
| 上游测试 | [命令](../../../runs/W45/P092/20261230T023129Z-upstream-test.EuVgF2/argv.sh) | [输出](../../../runs/W45/P092/20261230T023129Z-upstream-test.EuVgF2/stdout.log) | [退出码](../../../runs/W45/P092/20261230T023129Z-upstream-test.EuVgF2/exit-code.txt) |
| 课程断言 | [命令](../../../runs/W45/P092/20261230T020843Z-contract.yU2NPD/argv.sh) | [输出](../../../runs/W45/P092/20261230T020843Z-contract.yU2NPD/metrics.json) | [退出码](../../../runs/W45/P092/20261230T020843Z-contract.yU2NPD/exit-code.txt) |
