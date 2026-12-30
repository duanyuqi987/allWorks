# P149 jhacksman/OpenSCAD-MCP-Server 验收

W63，原记录 D11，仓库数字 ID 952239525。
固定 Git 提交 494bccf8d6ed0d3e01526a0c294099993e22f805。完整浅检出。本地 99 个文件，固定 Git 树 99 个路径。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码检出 | 通过 | [上游身份](https://api.github.com/repos/jhacksman/OpenSCAD-MCP-Server) |
| 环境 | 通过 | [exit-code.txt](../../runs/W63/P149/20261230T070804Z-build.bbc463/exit-code.txt) · [argv.sh](../../runs/W63/P149/20261230T070804Z-build.bbc463/argv.sh) · [stdout.log](../../runs/W63/P149/20261230T070804Z-build.bbc463/stdout.log) |
| 源码分析 | 通过 | [SOURCE_MAP.md](../../analysis/P149/SOURCE_MAP.md) |
| 离线实验 | 通过 | [exit-code.txt](../../runs/W63/P149/20261230T071510Z-offline.onbO1E/exit-code.txt) · [argv.sh](../../runs/W63/P149/20261230T071510Z-offline.onbO1E/argv.sh) · [stdout.log](../../runs/W63/P149/20261230T071510Z-offline.onbO1E/stdout.log) |
| 官方案例 | 通过 | [exit-code.txt](../../runs/W63/P149/20261230T071405Z-official.99URLv/exit-code.txt) · [argv.sh](../../runs/W63/P149/20261230T071405Z-official.99URLv/argv.sh) · [stdout.log](../../runs/W63/P149/20261230T071405Z-official.99URLv/stdout.log) |
| 上游测试 | 通过 | [exit-code.txt](../../runs/W63/P149/20261230T072348Z-upstream-test.nE6rbb/exit-code.txt) · [argv.sh](../../runs/W63/P149/20261230T072348Z-upstream-test.nE6rbb/argv.sh) · [stdout.log](../../runs/W63/P149/20261230T072348Z-upstream-test.nE6rbb/stdout.log) |
| 课程自动化 | 通过 | [exit-code.txt](../../runs/W63/P149/20261230T072608Z-contract.3nhcKl/exit-code.txt) · [argv.sh](../../runs/W63/P149/20261230T072608Z-contract.3nhcKl/argv.sh) · [stdout.log](../../runs/W63/P149/20261230T072608Z-contract.3nhcKl/stdout.log) |
| 静态源码检查 | 通过 | [上游入口与解析结果](SOURCE_INDEX.md) |

[SOURCE_MAP.md](SOURCE_MAP.md) · [EXPERIMENT.md](EXPERIMENT.md) · [source_scope.txt](source_scope.txt)

本机 OpenSCAD 2021.01 的 MCP 实际生成 2×3×4 mm 模型及四视图。三角面 12、体积 24 mm³。原版上游测试 61 项全部通过。
