# W19 P030 逐仓验收

提交 `2d1b39bf761a8c4e9eac9b0594a34da493c41dfd`。 [上游仓库](https://github.com/amazon-far/holosoma)

案例环境为 CPU。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W19/P030/checkout.json) |
| 环境 | 通过 | [cmake-cache.txt](../../../runs/W19/P030/20261230T021637Z-build.FqUBuT/cmake-cache.txt) · [exit-code.txt](../../../runs/W19/P030/20261230T021637Z-build.FqUBuT/exit-code.txt) |
| 源码分析 | 通过 | [source.md](../../../projects/W19/P030/source.md) |
| 官方案例 | 通过 | [stdout.log](../../../runs/W19/P030/20261230T022715Z-official.2mLscS/stdout.log) · [exit-code.txt](../../../runs/W19/P030/20261230T022715Z-official.2mLscS/exit-code.txt) |
| 上游测试 | 通过 | [stdout.log](../../../runs/W19/P030/20261230T022718Z-upstream-test.0eHZvq/stdout.log) · [exit-code.txt](../../../runs/W19/P030/20261230T022718Z-upstream-test.0eHZvq/exit-code.txt) |
| 课程自动化 | 通过 | [stderr.log](../../../runs/W19/P030/20261230T022723Z-contract.TSvpXe/stderr.log) · [exit-code.txt](../../../runs/W19/P030/20261230T022723Z-contract.TSvpXe/exit-code.txt) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P030 G1 原生 C++ 官方 ExampleApp 100 次真实模型推理通过。上游 117 项通过、2 项 TensorRT 条件跳过，课程 2 项通过。
