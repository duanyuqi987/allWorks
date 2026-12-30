# W09 P039 逐仓验收

提交 `6e8806816b533e4d13ddbb95ffa907b797060a62`。 [上游仓库](https://github.com/NVlabs/FoundationStereo)

案例环境为 CUDA。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W09/P039/checkout.json) |
| 环境 | 通过 | [exit-code.txt](../../../runs/W09/P039/20261230T065311Z-build.hOWRlh/exit-code.txt) · [argv.sh](../../../runs/W09/P039/20261230T065311Z-build.hOWRlh/argv.sh) · [pip-freeze.txt](../../../runs/W09/P039/20261230T065311Z-build.hOWRlh/pip-freeze.txt) |
| 源码分析 | 通过 | [source.md](../../../projects/W09/P039/source.md) |
| 官方案例 | 通过 | [exit-code.txt](../../../runs/W09/P039/20261230T071050Z-official.egeFsX/exit-code.txt) · [argv.sh](../../../runs/W09/P039/20261230T071050Z-official.egeFsX/argv.sh) · [metrics.json](../../../runs/W09/P039/20261230T071050Z-official.egeFsX/metrics.json) |
| 上游测试 | 无独立测试 | [source.md](../../../projects/W09/P039/source.md) |
| 课程自动化 | 通过 | [exit-code.txt](../../../runs/W09/P039/20261230T071150Z-contract.kJEx1m/exit-code.txt) · [argv.sh](../../../runs/W09/P039/20261230T071150Z-contract.kJEx1m/argv.sh) · [metrics.json](../../../runs/W09/P039/20261230T071150Z-contract.kJEx1m/metrics.json) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P039 RTX 5080 下跑通官方双目样例，有效深度占比 90.64%，点云 117465 点，深度中位数 0.5064 m。独立复跑有效深度最大绝对差 0。固定源码未找到独立测试套件。
