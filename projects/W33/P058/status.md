# W33 P058 逐仓验收

提交 `30dbae43de808be99772ec9b5563dde1b3cec483`。 [上游仓库](https://github.com/OHF-Voice/piper1-gpl)

案例环境为 CPU。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W33/P058/checkout.json) |
| 环境 | 通过 | [exit-code.txt](../../../runs/W33/P058/20261229T102356Z-env.yHxbWM/exit-code.txt) · [pip-freeze.txt](../../../runs/W33/P058/20261229T102356Z-env.yHxbWM/pip-freeze.txt) |
| 源码分析 | 通过 | [source.md](../../../projects/W33/P058/source.md) |
| 官方案例 | 通过 | [exit-code.txt](../../../runs/W33/P058/20261229T102400Z-official.Rur4qk/exit-code.txt) · [argv.sh](../../../runs/W33/P058/20261229T102400Z-official.Rur4qk/argv.sh) · [sample.wav](../../../runs/W33/P058/20261229T102400Z-official.Rur4qk/sample.wav) |
| 上游测试 | 通过 | [exit-code.txt](../../../runs/W33/P058/20261229T102622Z-upstream-test.XEBqMo/exit-code.txt) · [argv.sh](../../../runs/W33/P058/20261229T102622Z-upstream-test.XEBqMo/argv.sh) · [stdout.log](../../../runs/W33/P058/20261229T102622Z-upstream-test.XEBqMo/stdout.log) |
| 课程自动化 | 通过 | [exit-code.txt](../../../runs/W33/P058/20261229T102622Z-contract.hb8h3z/exit-code.txt) · [argv.sh](../../../runs/W33/P058/20261229T102622Z-contract.hb8h3z/argv.sh) · [stdout.log](../../../runs/W33/P058/20261229T102622Z-contract.hb8h3z/stdout.log) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P058 中文官方语音输出 22050 Hz 单声道，时长 4.296 s。上游音素类型测试 9 项通过。
