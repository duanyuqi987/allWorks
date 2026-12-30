# W34 P060 逐仓验收

提交 `0f8a12e8a651062fdee9c33a894bdccd3a8513f1`。 [上游仓库](https://github.com/fishaudio/fish-speech)

案例环境为 CPU。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W34/P060/checkout.json) |
| 环境 | 通过 | [exit-code.txt](../../../runs/W34/P060/20261230T022605Z-env.OXoHjw/exit-code.txt) · [argv.sh](../../../runs/W34/P060/20261230T022605Z-env.OXoHjw/argv.sh) · [python.txt](../../../runs/W34/P060/20261230T022605Z-env.OXoHjw/python.txt) |
| 源码分析 | 通过 | [source.md](../../../projects/W34/P060/source.md) |
| 官方案例 | 通过 | [exit-code.txt](../../../runs/W34/P060/20261230T023256Z-official.CoKfC5/exit-code.txt) · [argv.sh](../../../runs/W34/P060/20261230T023256Z-official.CoKfC5/argv.sh) · [metrics.json](../../../runs/W34/P060/20261230T023256Z-official.CoKfC5/metrics.json) |
| 上游测试 | 通过 | [exit-code.txt](../../../runs/W34/P060/20261230T023355Z-upstream-test.ncNf07/exit-code.txt) · [argv.sh](../../../runs/W34/P060/20261230T023355Z-upstream-test.ncNf07/argv.sh) · [stdout.log](../../../runs/W34/P060/20261230T023355Z-upstream-test.ncNf07/stdout.log) |
| 课程自动化 | 通过 | [exit-code.txt](../../../runs/W34/P060/20261230T023334Z-contract.QqN4tF/exit-code.txt) · [argv.sh](../../../runs/W34/P060/20261230T023334Z-contract.QqN4tF/argv.sh) · [metrics.json](../../../runs/W34/P060/20261230T023334Z-contract.QqN4tF/metrics.json) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P060 实际编解码 44100 Hz、190464 个样本、码流 10×93，独立解码 PCM 一致，上游 12 项通过。
