# W31 P052 逐仓验收

提交 `c331e9ca30b539cb5104150cabd654b6d6cd011c`。 [上游仓库](https://github.com/ggml-org/whisper.cpp)

案例环境为 CPU。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W31/P052/checkout.json) |
| 环境 | 通过 | [exit-code.txt](../../../runs/W31/P052/20261229T101446Z-build.S7hIQJ/exit-code.txt) |
| 源码分析 | 通过 | [source.md](../../../projects/W31/P052/source.md) |
| 官方案例 | 通过 | [exit-code.txt](../../../runs/W31/P052/20261229T101649Z-official.y2Ld2y/exit-code.txt) · [argv.sh](../../../runs/W31/P052/20261229T101649Z-official.y2Ld2y/argv.sh) · [stdout.log](../../../runs/W31/P052/20261229T101649Z-official.y2Ld2y/stdout.log) · [stderr.log](../../../runs/W31/P052/20261229T101649Z-official.y2Ld2y/stderr.log) · [inputs.sha256](../../../runs/W31/P052/20261229T101649Z-official.y2Ld2y/inputs.sha256) |
| 上游测试 | 通过 | [exit-code.txt](../../../runs/W31/P052/20261229T101839Z-upstream-test.1o83wd/exit-code.txt) · [argv.sh](../../../runs/W31/P052/20261229T101839Z-upstream-test.1o83wd/argv.sh) |
| 课程自动化 | 通过 | [exit-code.txt](../../../runs/W31/P052/20261229T101950Z-contract.uJtZcl/exit-code.txt) · [argv.sh](../../../runs/W31/P052/20261229T101950Z-contract.uJtZcl/argv.sh) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P052 whisper.cpp 官方 JFK 样例输出两段，22 个参考词 WER 为 0%，末段时间 10.76 秒。上游 3 项测试通过。
