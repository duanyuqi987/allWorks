# W08 P038 逐仓验收

提交 `9e65e4dbe9568d23c546fcec53302b10445e109e`。 [上游仓库](https://github.com/apple-aiml-research/ml-depth-pro)

案例环境为 CPU。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W08/P038/checkout.json) |
| 环境 | 通过 | [exit-code.txt](../../../runs/W08/P038/20261229T100339Z-env.FWtVzS/exit-code.txt) |
| 源码分析 | 通过 | [source.md](../../../projects/W08/P038/source.md) |
| 官方案例 | 通过 | [exit-code.txt](../../../runs/W08/P038/20261229T101446Z-official.c5ogdI/exit-code.txt) · [argv.sh](../../../runs/W08/P038/20261229T101446Z-official.c5ogdI/argv.sh) · [stderr.log](../../../runs/W08/P038/20261229T101446Z-official.c5ogdI/stderr.log) · [inputs.sha256](../../../runs/W08/P038/20261229T101446Z-official.c5ogdI/inputs.sha256) |
| 上游测试 | 无独立测试 | [source.md](../../../projects/W08/P038/source.md) |
| 课程自动化 | 通过 | [exit-code.txt](../../../runs/W08/P038/20261229T101545Z-contract.LHkZhe/exit-code.txt) · [argv.sh](../../../runs/W08/P038/20261229T101545Z-contract.LHkZhe/argv.sh) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P038 两次执行官方 Depth Pro，2268×3024 米制深度范围 0.609136 至 3.076764 m，测试 2 项。
