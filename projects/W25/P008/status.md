# W25 P008 逐仓验收

提交 `587ed375ee973de7762e27d95d9a28c72f8e4060`。 [上游仓库](https://github.com/EdgeTX/edgetx)

案例环境为 仿真。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W25/P008/checkout.json) |
| 环境 | 通过 | [exit-code.txt](../../../runs/W25/P008/20261230T015552Z-env.PJmLLc/exit-code.txt) · [argv.sh](../../../runs/W25/P008/20261230T015552Z-env.PJmLLc/argv.sh) · [stdout.log](../../../runs/W25/P008/20261230T015552Z-env.PJmLLc/stdout.log) · [stderr.log](../../../runs/W25/P008/20261230T015552Z-env.PJmLLc/stderr.log) |
| 源码分析 | 通过 | [source.md](../../../projects/W25/P008/source.md) |
| 官方案例 | 通过 | [exit-code.txt](../../../runs/W25/P008/20261230T015844Z-official.5fm49j/exit-code.txt) · [argv.sh](../../../runs/W25/P008/20261230T015844Z-official.5fm49j/argv.sh) · [stdout.log](../../../runs/W25/P008/20261230T015844Z-official.5fm49j/stdout.log) · [stderr.log](../../../runs/W25/P008/20261230T015844Z-official.5fm49j/stderr.log) |
| 上游测试 | 通过 | [exit-code.txt](../../../runs/W25/P008/20261230T015844Z-upstream-test.W3iBAG/exit-code.txt) · [argv.sh](../../../runs/W25/P008/20261230T015844Z-upstream-test.W3iBAG/argv.sh) · [stdout.log](../../../runs/W25/P008/20261230T015844Z-upstream-test.W3iBAG/stdout.log) |
| 课程自动化 | 通过 | [exit-code.txt](../../../runs/W25/P008/20261230T015944Z-contract.iD5E6j/exit-code.txt) · [argv.sh](../../../runs/W25/P008/20261230T015944Z-contract.iD5E6j/argv.sh) · [stdout.log](../../../runs/W25/P008/20261230T015944Z-contract.iD5E6j/stdout.log) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P008 EdgeTX SDL 软件窗口启动，原生 256 项测试通过，非法宽度被拒。
