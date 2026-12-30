# W18 P027 逐仓验收

提交 `df5320cc47dd8cad97961bdfabfe402dd62ad999`。 [上游仓库](https://github.com/LeCAR-Lab/ASAP)

案例环境为 仿真。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W18/P027/checkout.json) |
| 环境 | 通过 | [pip-freeze.txt](../../../runs/W18/P027/20261230T015740Z-env.ItL0uf/pip-freeze.txt) · [exit-code.txt](../../../runs/W18/P027/20261230T015740Z-env.ItL0uf/exit-code.txt) |
| 源码分析 | 通过 | [source.md](../../../projects/W18/P027/source.md) |
| 官方案例 | 通过 | [metrics.json](../../../runs/W18/P027/20261230T015841Z-official.Zi8ubl/metrics.json) · [metrics.json](../../../runs/W18/P027/20261230T015844Z-official.xkzNNp/metrics.json) · [exit-code.txt](../../../runs/W18/P027/20261230T015841Z-official.Zi8ubl/exit-code.txt) · [exit-code.txt](../../../runs/W18/P027/20261230T015844Z-official.xkzNNp/exit-code.txt) |
| 上游测试 | 无独立测试 | [source.md](../../../projects/W18/P027/source.md) |
| 课程自动化 | 通过 | [metrics.json](../../../runs/W18/P027/20261230T015847Z-contract.rXu0AQ/metrics.json) · [stdout.log](../../../runs/W18/P027/20261230T015847Z-contract.rXu0AQ/stdout.log) · [exit-code.txt](../../../runs/W18/P027/20261230T015847Z-contract.rXu0AQ/exit-code.txt) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P027 官方步态 ONNX 通过本机 DDS 独立域控制原 MuJoCo 场景，两次各 400 物理步及 100 轮指令往返。无首帧停止输出和 10 轮本地对照通过。
