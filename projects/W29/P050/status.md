# W29 P050 逐仓验收

提交 `446da2ad95fc90d67a3b12e12ea3f5410b9b3ec4`。 [上游仓库](https://github.com/snakers4/silero-vad)

案例环境为 CPU。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W29/P050/checkout.json) |
| 环境 | 通过 | [exit-code.txt](../../../runs/W29/P050/20261229T101412Z-env.ykUwW7/exit-code.txt) |
| 源码分析 | 通过 | [source.md](../../../projects/W29/P050/source.md) |
| 官方案例 | 通过 | [exit-code.txt](../../../runs/W29/P050/20261229T101735Z-official.zQT8m4/exit-code.txt) · [argv.sh](../../../runs/W29/P050/20261229T101735Z-official.zQT8m4/argv.sh) · [stdout.log](../../../runs/W29/P050/20261229T101735Z-official.zQT8m4/stdout.log) · [inputs.sha256](../../../runs/W29/P050/20261229T101735Z-official.zQT8m4/inputs.sha256) · [metrics.json](../../../runs/W29/P050/20261229T101735Z-official.zQT8m4/metrics.json) |
| 上游测试 | 通过 | [exit-code.txt](../../../runs/W29/P050/20261229T101648Z-upstream-test.Yx1rqE/exit-code.txt) · [argv.sh](../../../runs/W29/P050/20261229T101648Z-upstream-test.Yx1rqE/argv.sh) |
| 课程自动化 | 通过 | [exit-code.txt](../../../runs/W29/P050/20261229T101735Z-official.zQT8m4/exit-code.txt) · [argv.sh](../../../runs/W29/P050/20261229T101735Z-official.zQT8m4/argv.sh) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P050 Silero VAD 在公开演讲的 11 秒样本上得到 5 段，1 秒全静音返回空。上游 22 项通过。
