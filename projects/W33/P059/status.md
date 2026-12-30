# W33 P059 逐仓验收

提交 `dfb907a02bba8152ca444717ca5d78747ccb4bec`。 [上游仓库](https://github.com/hexgrad/kokoro)

案例环境为 CPU。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W33/P059/checkout.json) |
| 环境 | 通过 | [exit-code.txt](../../../runs/W33/P059/20261230T014928Z-env.kD71pq/exit-code.txt) · [argv.sh](../../../runs/W33/P059/20261230T014928Z-env.kD71pq/argv.sh) · [pip-freeze.txt](../../../runs/W33/P059/20261230T014928Z-env.kD71pq/pip-freeze.txt) |
| 源码分析 | 通过 | [source.md](../../../projects/W33/P059/source.md) |
| 官方案例 | 通过 | [exit-code.txt](../../../runs/W33/P059/20261230T014956Z-official.7YTUJg/exit-code.txt) · [argv.sh](../../../runs/W33/P059/20261230T014956Z-official.7YTUJg/argv.sh) · [metrics.json](../../../runs/W33/P059/20261230T014956Z-official.7YTUJg/metrics.json) |
| 上游测试 | 通过 | [exit-code.txt](../../../runs/W33/P059/20261230T015522Z-upstream-test.BAwphf/exit-code.txt) · [argv.sh](../../../runs/W33/P059/20261230T015522Z-upstream-test.BAwphf/argv.sh) · [stdout.log](../../../runs/W33/P059/20261230T015522Z-upstream-test.BAwphf/stdout.log) |
| 课程自动化 | 通过 | [exit-code.txt](../../../runs/W33/P059/20261230T015011Z-contract.0xknZq/exit-code.txt) · [argv.sh](../../../runs/W33/P059/20261230T015011Z-contract.0xknZq/argv.sh) · [metrics.json](../../../runs/W33/P059/20261230T015011Z-contract.0xknZq/metrics.json) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P059 原版 CPU TTS 输出 24 kHz、1.875 s。原版可选 STFT 2 项失败，课程隔离修复后上游 4 项通过。
