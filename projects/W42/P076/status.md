# W42 P076 逐仓验收

提交 `fb2d8d0d31b2ad1203c291c9f304a53e833d360f`。 [上游仓库](https://github.com/browser-use/browser-use)

案例环境为 CPU。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W42/P076/checkout.json) |
| 环境 | 通过 | [exit-code.txt](../../../runs/W42/P076/20261230T023459Z-env.FLhxbm/exit-code.txt) · [requirements.lock](../../../runs/W42/P076/20261230T023459Z-env.FLhxbm/requirements.lock) |
| 源码分析 | 通过 | [source.md](../../../projects/W42/P076/source.md) |
| 官方案例 | 通过 | [exit-code.txt](../../../runs/W42/P076/20261230T023831Z-official.U3xSr3/exit-code.txt) · [result.json](../../../runs/W42/P076/20261230T023831Z-official.U3xSr3/result.json) |
| 上游测试 | 通过 | [exit-code.txt](../../../runs/W42/P076/20261230T023831Z-upstream-test.0x70K4/exit-code.txt) · [stdout.log](../../../runs/W42/P076/20261230T023831Z-upstream-test.0x70K4/stdout.log) |
| 课程自动化 | 通过 | [exit-code.txt](../../../runs/W42/P076/20261230T024155Z-contract.6I7lSz/exit-code.txt) · [stdout.log](../../../runs/W42/P076/20261230T024155Z-contract.6I7lSz/stdout.log) · [result.json](../../../runs/W42/P076/20261230T023831Z-official.U3xSr3/result.json) · [exit-code.txt](../../../runs/W42/P076/20261230T023831Z-official.U3xSr3/exit-code.txt) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P076 Browser Use 本地 README 入口在独立 Chromium 实跑，正例 idle→confirmed、负对照 idle→idle，5 项真实浏览器测试和 4 项启动边界测试通过。模型消息使用上游测试的固定回放。
