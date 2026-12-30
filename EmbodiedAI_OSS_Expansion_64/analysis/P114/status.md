# P114 stack-of-tasks/pinocchio 验收

W54，原记录 B05，仓库数字 ID 24897645。
固定 Git 提交 80621ed3260e4c3d86b33bd366139c547a7b9fd1。稀疏检出。本地 163 个文件，固定 Git 树 1419 个路径。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码检出 | 通过 | [上游身份](https://api.github.com/repos/stack-of-tasks/pinocchio) |
| 环境 | 通过 | [exit-code.txt](../../runs/W54/P114/20261230T070716Z-env.jMZVzt/exit-code.txt) · [argv.sh](../../runs/W54/P114/20261230T070716Z-env.jMZVzt/argv.sh) · [stdout.log](../../runs/W54/P114/20261230T070716Z-env.jMZVzt/stdout.log) |
| 源码分析 | 通过 | [SOURCE_MAP.md](../../analysis/P114/SOURCE_MAP.md) |
| 离线实验 | 通过 | [exit-code.txt](../../runs/W54/P114/20261230T071150Z-offline.479anU/exit-code.txt) · [argv.sh](../../runs/W54/P114/20261230T071150Z-offline.479anU/argv.sh) · [stdout.log](../../runs/W54/P114/20261230T071150Z-offline.479anU/stdout.log) |
| 官方案例 | 通过 | [exit-code.txt](../../runs/W54/P114/20261230T070857Z-official.143Y6y/exit-code.txt) · [argv.sh](../../runs/W54/P114/20261230T070857Z-official.143Y6y/argv.sh) · [stdout.log](../../runs/W54/P114/20261230T070857Z-official.143Y6y/stdout.log) |
| 上游测试 | 通过 | [exit-code.txt](../../runs/W54/P114/20261230T071050Z-upstream-test.qIUZI0/exit-code.txt) · [argv.sh](../../runs/W54/P114/20261230T071050Z-upstream-test.qIUZI0/argv.sh) · [stdout.log](../../runs/W54/P114/20261230T071050Z-upstream-test.qIUZI0/stdout.log) |
| 课程自动化 | 通过 | [exit-code.txt](../../runs/W54/P114/20261230T071150Z-contract.zGavsF/exit-code.txt) · [argv.sh](../../runs/W54/P114/20261230T071150Z-contract.zGavsF/argv.sh) · [stdout.log](../../runs/W54/P114/20261230T071150Z-contract.zGavsF/stdout.log) |
| 静态源码检查 | 通过 | [上游入口与解析结果](SOURCE_INDEX.md) |

[SOURCE_MAP.md](SOURCE_MAP.md) · [EXPERIMENT.md](EXPERIMENT.md) · [source_scope.txt](source_scope.txt)

Pinocchio 4.1.0 的原版六轴示例和 8 项上游绑定测试通过。16 组 RNEA/ABA 最大加速度残差 4.885e-15，质量矩阵均为正定。
