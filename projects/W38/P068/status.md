# W38 P068 逐仓验收

提交 `c4e2fbddae79fc6aa7a13b61095af98494dbb090`。 [上游仓库](https://github.com/stanfordnlp/dspy)

案例环境为 本地服务。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W38/P068/checkout.json) |
| 环境 | 通过 | [exit-code.txt](../../../runs/W38/P068/20261229T103617Z-env.PceyEE/exit-code.txt) · [argv.sh](../../../runs/W38/P068/20261229T103617Z-env.PceyEE/argv.sh) · [pip-freeze.txt](../../../runs/W38/P068/20261229T103617Z-env.PceyEE/pip-freeze.txt) |
| 源码分析 | 通过 | [source.md](../../../projects/W38/P068/source.md) |
| 官方案例 | 通过 | [exit-code.txt](../../../runs/W38/P068/20261229T103803Z-official.IKYjX7/exit-code.txt) · [argv.sh](../../../runs/W38/P068/20261229T103803Z-official.IKYjX7/argv.sh) · [metrics.json](../../../runs/W38/P068/20261229T103803Z-official.IKYjX7/metrics.json) |
| 上游测试 | 通过 | [exit-code.txt](../../../runs/W38/P068/20261229T103747Z-upstream-test.7PlZzx/exit-code.txt) · [argv.sh](../../../runs/W38/P068/20261229T103747Z-upstream-test.7PlZzx/argv.sh) · [stdout.log](../../../runs/W38/P068/20261229T103747Z-upstream-test.7PlZzx/stdout.log) |
| 课程自动化 | 通过 | [exit-code.txt](../../../runs/W38/P068/20261229T103806Z-contract.3KOARG/exit-code.txt) · [argv.sh](../../../runs/W38/P068/20261229T103806Z-contract.3KOARG/argv.sh) · [metrics.json](../../../runs/W38/P068/20261229T103806Z-contract.3KOARG/metrics.json) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P068 DSPy 3.5.1 通过本机 llama-server 得到两条正确的结构化分类，拒绝超出枚举的值。上游 52 项签名测试通过。
