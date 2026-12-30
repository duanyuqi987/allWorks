# W26 P009 逐仓验收

提交 `368f636e6de3c8b776d62b1ab5d96cd8d1164bd8`。 [上游仓库](https://github.com/OpenHD/OpenHD)

案例环境为 本地服务。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W26/P009/checkout.json) |
| 环境 | 通过 | [exit-code.txt](../../../runs/W26/P009/20261230T015737Z-env.KuBylO/exit-code.txt) · [argv.sh](../../../runs/W26/P009/20261230T015737Z-env.KuBylO/argv.sh) · [stdout.log](../../../runs/W26/P009/20261230T015737Z-env.KuBylO/stdout.log) · [stderr.log](../../../runs/W26/P009/20261230T015737Z-env.KuBylO/stderr.log) |
| 源码分析 | 通过 | [source.md](../../../projects/W26/P009/source.md) |
| 官方案例 | 通过 | [exit-code.txt](../../../runs/W26/P009/20261230T015944Z-official.BMjhh5/exit-code.txt) · [argv.sh](../../../runs/W26/P009/20261230T015944Z-official.BMjhh5/argv.sh) · [stdout.log](../../../runs/W26/P009/20261230T015944Z-official.BMjhh5/stdout.log) |
| 上游测试 | 通过 | [exit-code.txt](../../../runs/W26/P009/20261230T015944Z-upstream-test.ITEFNA/exit-code.txt) · [argv.sh](../../../runs/W26/P009/20261230T015944Z-upstream-test.ITEFNA/argv.sh) · [stdout.log](../../../runs/W26/P009/20261230T015944Z-upstream-test.ITEFNA/stdout.log) |
| 课程自动化 | 通过 | [exit-code.txt](../../../runs/W26/P009/20261230T020100Z-contract.XsNAf0/exit-code.txt) · [argv.sh](../../../runs/W26/P009/20261230T020100Z-contract.XsNAf0/argv.sh) · [stdout.log](../../../runs/W26/P009/20261230T020100Z-contract.XsNAf0/stdout.log) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P009 OpenHD portable ground 成功构建，UDP 回环和 3 项目标通过，未知参数被拒。
