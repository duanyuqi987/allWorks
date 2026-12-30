# W46 P095 逐仓验收

提交 `949f45d0deb5a2d16631e8b4cf1c3e0ac25a8b05`。 [上游仓库](https://github.com/louislam/uptime-kuma)

案例环境为 本地服务。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W46/P095/checkout.json) |
| 环境 | 通过 | [exit-code.txt](../../../runs/W46/P095/20261230T015643Z-env.rVdk07/exit-code.txt) · [argv.sh](../../../runs/W46/P095/20261230T015643Z-env.rVdk07/argv.sh) · [stdout.log](../../../runs/W46/P095/20261230T015643Z-env.rVdk07/stdout.log) |
| 源码分析 | 通过 | [source.md](../../../projects/W46/P095/source.md) |
| 官方案例 | 通过 | [exit-code.txt](../../../runs/W46/P095/20261230T021312Z-official.8nGVmL/exit-code.txt) · [argv.sh](../../../runs/W46/P095/20261230T021312Z-official.8nGVmL/argv.sh) · [metrics.json](../../../runs/W46/P095/20261230T021312Z-official.8nGVmL/metrics.json) |
| 上游测试 | 通过 | [exit-code.txt](../../../runs/W46/P095/20261230T021320Z-upstream-test.ipzRDL/exit-code.txt) · [argv.sh](../../../runs/W46/P095/20261230T021320Z-upstream-test.ipzRDL/argv.sh) · [stdout.log](../../../runs/W46/P095/20261230T021320Z-upstream-test.ipzRDL/stdout.log) |
| 课程自动化 | 通过 | [exit-code.txt](../../../runs/W46/P095/20261230T021320Z-contract.IXlq5U/exit-code.txt) · [argv.sh](../../../runs/W46/P095/20261230T021320Z-contract.IXlq5U/argv.sh) · [metrics.json](../../../runs/W46/P095/20261230T021320Z-contract.IXlq5U/metrics.json) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P095 真实本机实例验证 Push 心跳 HTTP 200、未知令牌 HTTP 404。上游条件测试 20 项通过。
