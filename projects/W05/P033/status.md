# W05 P033 逐仓验收

提交 `49486f61fb25722cbcf586b7f4320921d46fb38e`。 [上游仓库](https://github.com/opencv/opencv)

案例环境为 CPU。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W05/P033/checkout.json) |
| 环境 | 通过 | [pip-freeze.txt](../../../runs/W05/P033/20261229T094715Z-env.bEp8Vn/pip-freeze.txt) · [exit-code.txt](../../../runs/W05/P033/20261229T094715Z-env.bEp8Vn/exit-code.txt) |
| 源码分析 | 通过 | [source.md](../../../projects/W05/P033/source.md) |
| 官方案例 | 通过 | [stdout.log](../../../runs/W05/P033/20261229T095103Z-official.o0PtSI/stdout.log) · [inputs.sha256](../../../runs/W05/P033/20261229T095103Z-official.o0PtSI/inputs.sha256) · [exit-code.txt](../../../runs/W05/P033/20261229T095103Z-official.o0PtSI/exit-code.txt) |
| 上游测试 | 通过 | [stderr.log](../../../runs/W05/P033/20261229T095103Z-upstream-test.aO0CA2/stderr.log) · [exit-code.txt](../../../runs/W05/P033/20261229T095103Z-upstream-test.aO0CA2/exit-code.txt) |
| 课程自动化 | 通过 | [stderr.log](../../../runs/W05/P033/20261229T095104Z-contract.TrCI6W/stderr.log) · [exit-code.txt](../../../runs/W05/P033/20261229T095104Z-contract.TrCI6W/exit-code.txt) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P033 13 帧棋盘图，RMS 0.196235113 px；官方案例复跑 2 次，上游测试 3 项，课程断言 2 项。
