# W32 P056 逐仓验收

提交 `b20d25c0039729d5377509de1e1cd3fb6fe7e910`。 [上游仓库](https://github.com/ggml-org/llama.cpp)

案例环境为 CPU。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W32/P056/checkout.json) |
| 环境 | 通过 | [exit-code.txt](../../../runs/W32/P056/20261229T101537Z-build.ULH3y0/exit-code.txt) |
| 源码分析 | 通过 | [source.md](../../../projects/W32/P056/source.md) |
| 官方案例 | 通过 | [exit-code.txt](../../../runs/W32/P056/20261229T102212Z-official.IUsNm2/exit-code.txt) · [argv.sh](../../../runs/W32/P056/20261229T102212Z-official.IUsNm2/argv.sh) · [stdout.log](../../../runs/W32/P056/20261229T102212Z-official.IUsNm2/stdout.log) · [stderr.log](../../../runs/W32/P056/20261229T102212Z-official.IUsNm2/stderr.log) · [inputs.sha256](../../../runs/W32/P056/20261229T102212Z-official.IUsNm2/inputs.sha256) |
| 上游测试 | 通过 | [exit-code.txt](../../../runs/W32/P056/20261229T102212Z-upstream-test.vxiYkU/exit-code.txt) · [argv.sh](../../../runs/W32/P056/20261229T102212Z-upstream-test.vxiYkU/argv.sh) |
| 课程自动化 | 通过 | [exit-code.txt](../../../runs/W32/P056/20261229T102245Z-contract.GuR5UJ/exit-code.txt) · [argv.sh](../../../runs/W32/P056/20261229T102245Z-contract.GuR5UJ/argv.sh) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P056 当前 llama.cpp 在 CPU 运行官方 Qwen3.5-0.8B Q4_0，输出 workcell-ready.。采样及语法解析上游测试 2 项通过。
