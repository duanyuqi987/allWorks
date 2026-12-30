# W39 P072 逐仓验收

提交 `3ad018d01cdd2227f8e0942c18b199df547503b5`。 [上游仓库](https://github.com/microsoft/markitdown)

案例环境为 CPU。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W39/P072/checkout.json) |
| 环境 | 通过 | [exit-code.txt](../../../runs/W39/P072/20261229T102149Z-env.2s59M1/exit-code.txt) |
| 源码分析 | 通过 | [source.md](../../../projects/W39/P072/source.md) |
| 官方案例 | 通过 | [exit-code.txt](../../../runs/W39/P072/20261229T102245Z-official.SHn0cV/exit-code.txt) · [argv.sh](../../../runs/W39/P072/20261229T102245Z-official.SHn0cV/argv.sh) · [stdout.log](../../../runs/W39/P072/20261229T102245Z-official.SHn0cV/stdout.log) · [stderr.log](../../../runs/W39/P072/20261229T102245Z-official.SHn0cV/stderr.log) · [inputs.sha256](../../../runs/W39/P072/20261229T102245Z-official.SHn0cV/inputs.sha256) |
| 上游测试 | 通过 | [exit-code.txt](../../../runs/W39/P072/20261229T102330Z-upstream-test.LET2MA/exit-code.txt) · [argv.sh](../../../runs/W39/P072/20261229T102330Z-upstream-test.LET2MA/argv.sh) |
| 课程自动化 | 通过 | [exit-code.txt](../../../runs/W39/P072/20261229T102356Z-contract.H9ma2l/exit-code.txt) · [argv.sh](../../../runs/W39/P072/20261229T102356Z-contract.H9ma2l/argv.sh) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P072 官方 MarkItDown CLI 转换 PDF 和 DOCX，输出分别为 5195 和 4652 字符，分离上游 PDF/CSV 测试通过。
