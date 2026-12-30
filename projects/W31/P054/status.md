# W31 P054 逐仓验收

提交 `4d40f91e0ddedf4bc7937aee5a2ca5862785a745`。 [上游仓库](https://github.com/k2-fsa/sherpa-onnx)

案例环境为 CPU。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W31/P054/checkout.json) |
| 环境 | 通过 | [exit-code.txt](../../../runs/W31/P054/20261230T013458Z-env.La7pvN/exit-code.txt) · [argv.sh](../../../runs/W31/P054/20261230T013458Z-env.La7pvN/argv.sh) · [pip-freeze.txt](../../../runs/W31/P054/20261230T013458Z-env.La7pvN/pip-freeze.txt) |
| 源码分析 | 通过 | [source.md](../../../projects/W31/P054/source.md) |
| 官方案例 | 通过 | [exit-code.txt](../../../runs/W31/P054/20261230T013838Z-official.SDtCJS/exit-code.txt) · [argv.sh](../../../runs/W31/P054/20261230T013838Z-official.SDtCJS/argv.sh) · [stdout.log](../../../runs/W31/P054/20261230T013838Z-official.SDtCJS/stdout.log) |
| 上游测试 | 通过 | [exit-code.txt](../../../runs/W31/P054/20261230T013839Z-upstream-test.z4sP5z/exit-code.txt) · [argv.sh](../../../runs/W31/P054/20261230T013839Z-upstream-test.z4sP5z/argv.sh) · [stdout.log](../../../runs/W31/P054/20261230T013839Z-upstream-test.z4sP5z/stdout.log) |
| 课程自动化 | 通过 | [exit-code.txt](../../../runs/W31/P054/20261230T014009Z-contract.IdqUcR/exit-code.txt) · [argv.sh](../../../runs/W31/P054/20261230T014009Z-contract.IdqUcR/argv.sh) · [metrics.json](../../../runs/W31/P054/20261230T014009Z-contract.IdqUcR/metrics.json) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P054 6.625 s 官方 WAV 18 词 WER 0%，8 kHz 对照 WER 9.09%，通过上游关闭时间戳测试。
