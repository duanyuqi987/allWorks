# W45 P092 逐仓验收

提交 `27a8c6b8ba594e23f2664f08d59dc4c5255c8c5b`。 [上游仓库](https://github.com/temporalio/temporal)

案例环境为 本地服务。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W45/P092/checkout.json) |
| 环境 | 通过 | [exit-code.txt](../../../runs/W45/P092/20261230T020127Z-env.7HSOFM/exit-code.txt) · [argv.sh](../../../runs/W45/P092/20261230T020127Z-env.7HSOFM/argv.sh) · [pip-freeze.txt](../../../runs/W45/P092/20261230T020127Z-env.7HSOFM/pip-freeze.txt) |
| 源码分析 | 通过 | [source.md](../../../projects/W45/P092/source.md) |
| 官方案例 | 通过 | [exit-code.txt](../../../runs/W45/P092/20261230T021012Z-official.QqmI4w/exit-code.txt) · [argv.sh](../../../runs/W45/P092/20261230T021012Z-official.QqmI4w/argv.sh) · [metrics.json](../../../runs/W45/P092/20261230T021012Z-official.QqmI4w/metrics.json) |
| 上游测试 | 通过 | [exit-code.txt](../../../runs/W45/P092/20261230T023129Z-upstream-test.EuVgF2/exit-code.txt) · [argv.sh](../../../runs/W45/P092/20261230T023129Z-upstream-test.EuVgF2/argv.sh) · [stdout.log](../../../runs/W45/P092/20261230T023129Z-upstream-test.EuVgF2/stdout.log) |
| 课程自动化 | 通过 | [exit-code.txt](../../../runs/W45/P092/20261230T020843Z-contract.yU2NPD/exit-code.txt) · [argv.sh](../../../runs/W45/P092/20261230T020843Z-contract.yU2NPD/argv.sh) · [metrics.json](../../../runs/W45/P092/20261230T020843Z-contract.yU2NPD/metrics.json) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P092 本地工作流验证直接成功、临时异常重试和不可重试失败。上游 Go 重试策略通过。
