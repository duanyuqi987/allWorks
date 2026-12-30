# W17 P025 逐仓验收

提交 `25f56db79ac411258b377b6d4ccba0c8ff3372ac`。 [上游仓库](https://github.com/YanjieZe/GMR)

案例环境为 CPU。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W17/P025/checkout.json) |
| 环境 | 通过 | [pip-freeze.txt](../../../runs/W17/P025/20261230T014747Z-env.LsIcdD/pip-freeze.txt) · [exit-code.txt](../../../runs/W17/P025/20261230T014747Z-env.LsIcdD/exit-code.txt) |
| 源码分析 | 通过 | [source.md](../../../projects/W17/P025/source.md) |
| 官方案例 | 通过 | [metrics.json](../../../runs/W17/P025/20261230T014917Z-official.22wlm3/metrics.json) · [metrics.json](../../../runs/W17/P025/20261230T015013Z-official.A6DYd9/metrics.json) · [exit-code.txt](../../../runs/W17/P025/20261230T014917Z-official.22wlm3/exit-code.txt) · [exit-code.txt](../../../runs/W17/P025/20261230T015013Z-official.A6DYd9/exit-code.txt) |
| 上游测试 | 通过 | [stdout.log](../../../runs/W17/P025/20261230T014939Z-upstream-test.PEOzor/stdout.log) · [exit-code.txt](../../../runs/W17/P025/20261230T014939Z-upstream-test.PEOzor/exit-code.txt) |
| 课程自动化 | 通过 | [stderr.log](../../../runs/W17/P025/20261230T014945Z-contract.4VDcFX/stderr.log) · [exit-code.txt](../../../runs/W17/P025/20261230T014945Z-contract.4VDcFX/exit-code.txt) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P025 官方 BVH 到 G1 在 CPU 转换 7840 帧、29 关节，两次轨迹字节一致，上游 7 项及课程 2 项通过。
