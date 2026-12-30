# W43 P079 逐仓验收

提交 `b4d85bcf2c5ac6435def69f0b1a7e4971d96d431`。 [上游仓库](https://github.com/trycua/cua)

案例环境为 CPU。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W43/P079/checkout.json) |
| 环境 | 通过 | [exit-code.txt](../../../runs/W43/P079/20261230T025726Z-env.hlUeRi/exit-code.txt) · [requirements.lock](../../../runs/W43/P079/20261230T025726Z-env.hlUeRi/requirements.lock) · [exit-code.txt](../../../runs/W43/P079/20261230T025617Z-env.mmeAR7/exit-code.txt) · [stdout.log](../../../runs/W43/P079/20261230T025617Z-env.mmeAR7/stdout.log) · [exit-code.txt](../../../runs/W43/P079/20261230T025212Z-env.TTW2bC/exit-code.txt) |
| 源码分析 | 通过 | [source.md](../../../projects/W43/P079/source.md) |
| 官方案例 | 通过 | [exit-code.txt](../../../runs/W43/P079/20261230T025749Z-official.O5ZGnj/exit-code.txt) · [result.json](../../../runs/W43/P079/20261230T025749Z-official.O5ZGnj/result.json) · [desktop.png](../../../runs/W43/P079/20261230T025749Z-official.O5ZGnj/desktop.png) · [desktop-control.png](../../../runs/W43/P079/20261230T025749Z-official.O5ZGnj/desktop-control.png) |
| 上游测试 | 通过 | [exit-code.txt](../../../runs/W43/P079/20261230T025749Z-upstream-test.6eqSox/exit-code.txt) · [stdout.log](../../../runs/W43/P079/20261230T025749Z-upstream-test.6eqSox/stdout.log) |
| 课程自动化 | 通过 | [exit-code.txt](../../../runs/W43/P079/20261230T025749Z-contract.PzrZjv/exit-code.txt) · [result.json](../../../runs/W43/P079/20261230T025749Z-contract.PzrZjv/result.json) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P079 专用 Xvfb 上的原生 ComputerService 返回两张 640×480 PNG；不同背景摘要不同。真实 SDK 命令保留退出码 7，60 项上游测试和真实 Shell/Files RPC 自动化通过。完整官方容器和 VM 未验收。
