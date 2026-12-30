# W34 P057 逐仓验收

提交 `cc812d31d4a9b05452a1b906b086f5417a4cbd4a`。 [上游仓库](https://github.com/resemble-ai/chatterbox)

案例环境为 CPU。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W34/P057/checkout.json) |
| 环境 | 通过 | [exit-code.txt](../../../runs/W34/P057/20261230T023627Z-env.JnFJ1J/exit-code.txt) · [argv.sh](../../../runs/W34/P057/20261230T023627Z-env.JnFJ1J/argv.sh) · [python.txt](../../../runs/W34/P057/20261230T023627Z-env.JnFJ1J/python.txt) |
| 源码分析 | 通过 | [source.md](../../../projects/W34/P057/source.md) |
| 官方案例 | 通过 | [exit-code.txt](../../../runs/W34/P057/20261230T023927Z-official.jqAYCm/exit-code.txt) · [argv.sh](../../../runs/W34/P057/20261230T023927Z-official.jqAYCm/argv.sh) · [metrics.json](../../../runs/W34/P057/20261230T023927Z-official.jqAYCm/metrics.json) |
| 上游测试 | 通过 | [exit-code.txt](../../../runs/W34/P057/20261230T023909Z-upstream-test.0XiF8I/exit-code.txt) · [argv.sh](../../../runs/W34/P057/20261230T023909Z-upstream-test.0XiF8I/argv.sh) · [stderr.log](../../../runs/W34/P057/20261230T023909Z-upstream-test.0XiF8I/stderr.log) |
| 课程自动化 | 通过 | [exit-code.txt](../../../runs/W34/P057/20261230T023953Z-contract.E4GD2P/exit-code.txt) · [argv.sh](../../../runs/W34/P057/20261230T023953Z-contract.E4GD2P/argv.sh) · [metrics.json](../../../runs/W34/P057/20261230T023953Z-contract.E4GD2P/metrics.json) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P057 Nano 语音合成 24000 Hz、4.12 秒，独立短句 2.16 秒，上游 6 项通过。
