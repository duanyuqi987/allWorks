# P148 Improbable-AI/walk-these-ways 验收

W60，原记录 C15，仓库数字 ID 566208187。
固定 Git 提交 0e7236bdc81ce855cbe3d70345a7899452bdeb1c。稀疏检出。本地 82 个文件，固定 Git 树 132 个路径。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码检出 | 通过 | [上游身份](https://api.github.com/repos/Improbable-AI/walk-these-ways) |
| 环境 | 受阻 | [exit-code.txt](../../runs/W60/P148/20261230T072427Z-env.abWPPT/exit-code.txt) · [stdout.log](../../runs/W60/P148/20261230T072427Z-env.abWPPT/stdout.log) |
| 源码分析 | 通过 | [SOURCE_MAP.md](../../analysis/P148/SOURCE_MAP.md) |
| 离线实验 | 待执行 | — |
| 官方案例 | 受阻 | — |
| 上游测试 | 待执行 | — |
| 课程自动化 | 待执行 | — |
| 静态源码检查 | 通过 | [上游入口与解析结果](SOURCE_INDEX.md) |

[SOURCE_MAP.md](SOURCE_MAP.md) · [ENV.md](ENV.md) · [source_scope.txt](source_scope.txt)

Walk These Ways 的本机探针确认独立 Isaac Gym 尚未部署。README 所需的正式仿真与测试等待许可和兼容环境。

- Isaac Gym 独立发行的许可与相应 Python、PhysX 版本需确认。
