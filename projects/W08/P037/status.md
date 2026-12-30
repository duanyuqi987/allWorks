# W08 P037 逐仓验收

提交 `a561b849ebae10a6f5ef49e26c83cbbcd36c71bf`。 [上游仓库](https://github.com/DepthAnything/Depth-Anything-V2)

案例环境为 CPU。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W08/P037/checkout.json) |
| 环境 | 通过 | [pip-freeze.txt](../../../runs/W08/P037/20261229T095904Z-env.ASOp1U/pip-freeze.txt) · [exit-code.txt](../../../runs/W08/P037/20261229T095904Z-env.ASOp1U/exit-code.txt) |
| 源码分析 | 通过 | [source.md](../../../projects/W08/P037/source.md) |
| 官方案例 | 通过 | [stdout.log](../../../runs/W08/P037/20261229T100133Z-official.cHowwm/stdout.log) · [inputs.sha256](../../../runs/W08/P037/20261229T100133Z-official.cHowwm/inputs.sha256) · [exit-code.txt](../../../runs/W08/P037/20261229T100133Z-official.cHowwm/exit-code.txt) |
| 上游测试 | 无独立测试 | [source.md](../../../projects/W08/P037/source.md) |
| 课程自动化 | 通过 | [stderr.log](../../../runs/W08/P037/20261229T100137Z-contract.TZBKox/stderr.log) · [exit-code.txt](../../../runs/W08/P037/20261229T100137Z-contract.TZBKox/exit-code.txt) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P037 官方 Small 图像双跑，浮点图为 1362×2048，相对深度范围约 0 到 10.128245，课程断言 2 项。
