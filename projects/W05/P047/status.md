# W05 P047 逐仓验收

提交 `1e7b17438687a0b0c1e5a7187321ac7044afe275`。 [上游仓库](https://github.com/isl-org/Open3D)

案例环境为 CPU。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W05/P047/checkout.json) |
| 环境 | 通过 | [pip-freeze.txt](../../../runs/W05/P047/20261229T095211Z-env.5mqTzI/pip-freeze.txt) · [exit-code.txt](../../../runs/W05/P047/20261229T095211Z-env.5mqTzI/exit-code.txt) |
| 源码分析 | 通过 | [source.md](../../../projects/W05/P047/source.md) |
| 官方案例 | 通过 | [stdout.log](../../../runs/W05/P047/20261229T095310Z-official.Ye7S0r/stdout.log) · [inputs.sha256](../../../runs/W05/P047/20261229T095310Z-official.Ye7S0r/inputs.sha256) · [exit-code.txt](../../../runs/W05/P047/20261229T095310Z-official.Ye7S0r/exit-code.txt) |
| 上游测试 | 通过 | [stdout.log](../../../runs/W05/P047/20261229T095315Z-upstream-test.u9NlwK/stdout.log) · [exit-code.txt](../../../runs/W05/P047/20261229T095315Z-upstream-test.u9NlwK/exit-code.txt) |
| 课程自动化 | 通过 | [stderr.log](../../../runs/W05/P047/20261229T095317Z-contract.jS5lfh/stderr.log) · [exit-code.txt](../../../runs/W05/P047/20261229T095317Z-contract.jS5lfh/exit-code.txt) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P047 官方 ICP 复跑 2 次，点到面 fitness 0.6209722，RMSE 0.006581453；上游测试 6 项，课程断言 3 项。
