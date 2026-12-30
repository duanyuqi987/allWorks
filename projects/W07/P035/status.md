# W07 P035 逐仓验收

提交 `b7a9c29f196edff0eb54dbe14588d7ae5e3dde28`。 [上游仓库](https://github.com/IDEA-Research/Grounded-SAM-2)

案例环境为 CPU。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W07/P035/checkout.json) |
| 环境 | 通过 | [pip-freeze.txt](../../../runs/W07/P035/20261229T100156Z-env.MqJZa4/pip-freeze.txt) · [exit-code.txt](../../../runs/W07/P035/20261229T100156Z-env.MqJZa4/exit-code.txt) |
| 源码分析 | 通过 | [source.md](../../../projects/W07/P035/source.md) |
| 官方案例 | 通过 | [stdout.log](../../../runs/W07/P035/20261229T100610Z-official.NNbKkl/stdout.log) · [inputs.sha256](../../../runs/W07/P035/20261229T100610Z-official.NNbKkl/inputs.sha256) · [exit-code.txt](../../../runs/W07/P035/20261229T100610Z-official.NNbKkl/exit-code.txt) |
| 上游测试 | 无独立测试 | [source.md](../../../projects/W07/P035/source.md) |
| 课程自动化 | 通过 | [stderr.log](../../../runs/W07/P035/20261229T100626Z-contract.ESCYUJ/stderr.log) · [exit-code.txt](../../../runs/W07/P035/20261229T100626Z-contract.ESCYUJ/exit-code.txt) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P035 CPU 图像掩膜与车辆视频复跑 2 次。连续 6 帧保持对象 ID 1、掩膜面积 1592 至 1781 px²，课程断言 3 项。
