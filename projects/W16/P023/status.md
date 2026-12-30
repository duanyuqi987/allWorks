# W16 P023 逐仓验收

提交 `cb1189039151c8aadaaa987b442da54383c87fab`。 [上游仓库](https://github.com/carlosferrazza/humanoid-bench)

案例环境为 仿真。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W16/P023/checkout.json) |
| 环境 | 通过 | [exit-code.txt](../../../runs/W16/P023/20261229T103729Z-env.8rQu3f/exit-code.txt) · [argv.sh](../../../runs/W16/P023/20261229T103729Z-env.8rQu3f/argv.sh) · [pip-freeze.txt](../../../runs/W16/P023/20261229T103729Z-env.8rQu3f/pip-freeze.txt) |
| 源码分析 | 通过 | [source.md](../../../projects/W16/P023/source.md) |
| 官方案例 | 通过 | [exit-code.txt](../../../runs/W16/P023/20261229T103937Z-official.d2f5MJ/exit-code.txt) · [argv.sh](../../../runs/W16/P023/20261229T103937Z-official.d2f5MJ/argv.sh) · [metrics.json](../../../runs/W16/P023/20261229T103937Z-official.d2f5MJ/metrics.json) |
| 上游测试 | 通过 | [exit-code.txt](../../../runs/W16/P023/20261229T103941Z-upstream-test.S9Gq0Y/exit-code.txt) · [argv.sh](../../../runs/W16/P023/20261229T103941Z-upstream-test.S9Gq0Y/argv.sh) · [stdout.log](../../../runs/W16/P023/20261229T103941Z-upstream-test.S9Gq0Y/stdout.log) |
| 课程自动化 | 通过 | [exit-code.txt](../../../runs/W16/P023/20261229T103949Z-contract.72gDnQ/exit-code.txt) · [argv.sh](../../../runs/W16/P023/20261229T103949Z-contract.72gDnQ/argv.sh) · [metrics.json](../../../runs/W16/P023/20261229T103949Z-contract.72gDnQ/metrics.json) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P023 官方 H1 随机动作案例在 MuJoCo 和 Mesa EGL 离屏跑 32 帧，动作维度 61。两次指标一致，时间上限按第 2 步截断。
