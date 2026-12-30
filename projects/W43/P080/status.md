# W43 P080 逐仓验收

提交 `20075509ce2717af1d8a2ea545511ec1fcd519dc`。 [上游仓库](https://github.com/mobile-next/mobile-mcp)

案例环境为 仿真。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W43/P080/checkout.json) |
| 环境 | 通过 | [exit-code.txt](../../../runs/W43/P080/20261230T021117Z-env.w8XZeg/exit-code.txt) · [argv.sh](../../../runs/W43/P080/20261230T021117Z-env.w8XZeg/argv.sh) · [stdout.log](../../../runs/W43/P080/20261230T021117Z-env.w8XZeg/stdout.log) |
| 源码分析 | 通过 | [source.md](../../../projects/W43/P080/source.md) |
| 官方案例 | 通过 | [exit-code.txt](../../../runs/W43/P080/20261230T064347Z-official.qkA3h9/exit-code.txt) · [argv.sh](../../../runs/W43/P080/20261230T064347Z-official.qkA3h9/argv.sh) · [metrics.json](../../../runs/W43/P080/20261230T064347Z-official.qkA3h9/metrics.json) |
| 上游测试 | 通过 | [exit-code.txt](../../../runs/W43/P080/20261230T022736Z-upstream-test.27ngOD/exit-code.txt) · [argv.sh](../../../runs/W43/P080/20261230T022736Z-upstream-test.27ngOD/argv.sh) · [stdout.log](../../../runs/W43/P080/20261230T022736Z-upstream-test.27ngOD/stdout.log) |
| 课程自动化 | 通过 | [exit-code.txt](../../../runs/W43/P080/20261230T064538Z-contract.Kxvjss/exit-code.txt) · [argv.sh](../../../runs/W43/P080/20261230T064538Z-contract.Kxvjss/argv.sh) · [metrics.json](../../../runs/W43/P080/20261230T064538Z-contract.Kxvjss/metrics.json) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P080 真实 MCP 在两个独立的 Android 模拟器中把课程计数器从 0 点击到 1，720×1280 截图前后变化，无效点击被拒绝。3 项上游测试通过。
