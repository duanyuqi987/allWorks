# W06 P036 逐仓验收

提交 `856dde20aee659246248e20734ef9ba5214f5e44`。 [上游仓库](https://github.com/IDEA-Research/GroundingDINO)

案例环境为 CPU。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W06/P036/checkout.json) |
| 环境 | 通过 | [pip-freeze.txt](../../../runs/W06/P036/20261229T095237Z-env.JGK7bC/pip-freeze.txt) · [exit-code.txt](../../../runs/W06/P036/20261229T095237Z-env.JGK7bC/exit-code.txt) |
| 源码分析 | 通过 | [source.md](../../../projects/W06/P036/source.md) |
| 官方案例 | 通过 | [stdout.log](../../../runs/W06/P036/20261229T100003Z-official.r6ouFE/stdout.log) · [inputs.sha256](../../../runs/W06/P036/20261229T100003Z-official.r6ouFE/inputs.sha256) · [exit-code.txt](../../../runs/W06/P036/20261229T100003Z-official.r6ouFE/exit-code.txt) |
| 上游测试 | 无独立测试 | [source.md](../../../projects/W06/P036/source.md) |
| 课程自动化 | 通过 | [stderr.log](../../../runs/W06/P036/20261229T100017Z-contract.ykNQ3v/stderr.log) · [exit-code.txt](../../../runs/W06/P036/20261229T100017Z-contract.ykNQ3v/exit-code.txt) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P036 CPU 官方图像复跑两次均得到 cat(0.82) 与 dog(0.56)。高阈值输出为空，课程断言 3 项。
