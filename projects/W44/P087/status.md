# W44 P087 逐仓验收

提交 `3b5bddd7d9c47439c782a8e32d32eaf6b977c5d4`。 [上游仓库](https://github.com/e2b-dev/E2B)

案例环境为 本地服务。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W44/P087/checkout.json) |
| 环境 | 通过 | [exit-code.txt](../../../runs/W44/P087/20261230T021312Z-env.29b5T8/exit-code.txt) · [argv.sh](../../../runs/W44/P087/20261230T021312Z-env.29b5T8/argv.sh) · [pip-freeze.txt](../../../runs/W44/P087/20261230T021312Z-env.29b5T8/pip-freeze.txt) |
| 源码分析 | 通过 | [source.md](../../../projects/W44/P087/source.md) |
| 官方案例 | 受阻 | [reproduction.md](../../../projects/W44/P087/reproduction.md) |
| 上游测试 | 通过 | [exit-code.txt](../../../runs/W44/P087/20261230T024205Z-upstream-test.W63wrw/exit-code.txt) · [argv.sh](../../../runs/W44/P087/20261230T024205Z-upstream-test.W63wrw/argv.sh) · [stdout.log](../../../runs/W44/P087/20261230T024205Z-upstream-test.W63wrw/stdout.log) |
| 课程自动化 | 通过 | [exit-code.txt](../../../runs/W44/P087/20261230T024637Z-contract.KQlIBT/exit-code.txt) · [argv.sh](../../../runs/W44/P087/20261230T024637Z-contract.KQlIBT/argv.sh) · [metrics.json](../../../runs/W44/P087/20261230T024637Z-contract.KQlIBT/metrics.json) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P087 固定 Python SDK 已部署。上游 173 项通过，本地创建和删除协议通过。真实沙箱待可用编排服务。
- P087 官方 Sandbox.create 后执行代码需要授权的 E2B API 或本机真实编排服务。
