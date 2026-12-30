# W35 P062 逐仓验收

提交 `7d96b511273d93a84ba1a1c762a89ea3a70477e1`。 [上游仓库](https://github.com/pipecat-ai/pipecat)

案例环境为 CPU。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W35/P062/checkout.json) |
| 环境 | 通过 | [exit-code.txt](../../../runs/W35/P062/20261230T013805Z-env.h3v6zW/exit-code.txt) · [argv.sh](../../../runs/W35/P062/20261230T013805Z-env.h3v6zW/argv.sh) · [python.txt](../../../runs/W35/P062/20261230T013805Z-env.h3v6zW/python.txt) |
| 源码分析 | 通过 | [source.md](../../../projects/W35/P062/source.md) |
| 官方案例 | 通过 | [exit-code.txt](../../../runs/W35/P062/20261230T014300Z-official.tMrc99/exit-code.txt) · [argv.sh](../../../runs/W35/P062/20261230T014300Z-official.tMrc99/argv.sh) · [stdout.log](../../../runs/W35/P062/20261230T014300Z-official.tMrc99/stdout.log) |
| 上游测试 | 通过 | [exit-code.txt](../../../runs/W35/P062/20261230T014009Z-upstream-test.exvii7/exit-code.txt) · [argv.sh](../../../runs/W35/P062/20261230T014009Z-upstream-test.exvii7/argv.sh) · [stdout.log](../../../runs/W35/P062/20261230T014009Z-upstream-test.exvii7/stdout.log) |
| 课程自动化 | 通过 | [exit-code.txt](../../../runs/W35/P062/20261230T014408Z-contract.VRTFys/exit-code.txt) · [argv.sh](../../../runs/W35/P062/20261230T014408Z-contract.VRTFys/argv.sh) · [metrics.json](../../../runs/W35/P062/20261230T014408Z-contract.VRTFys/metrics.json) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P062 原版心跳例在 10 s 触发超时回调，上游 59 项与 4 个子测试通过，过滤和结束对照通过。
