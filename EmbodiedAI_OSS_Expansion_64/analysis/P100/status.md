# P100 newton-physics/newton 验收

W50，原记录 A05，仓库数字 ID 970467647。
固定 Git 提交 59871638a8bf8c8a13b8cd3fe25c4a8b1d5809ca。稀疏检出。本地 1263 个文件，固定 Git 树 1830 个路径。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码检出 | 通过 | [上游身份](https://api.github.com/repos/newton-physics/newton) |
| 环境 | 通过 | [exit-code.txt](../../runs/W50/P100/20261230T070237Z-env.jm7gP0/exit-code.txt) · [argv.sh](../../runs/W50/P100/20261230T070237Z-env.jm7gP0/argv.sh) · [stdout.log](../../runs/W50/P100/20261230T070237Z-env.jm7gP0/stdout.log) |
| 源码分析 | 通过 | [SOURCE_MAP.md](../../analysis/P100/SOURCE_MAP.md) |
| 离线实验 | 通过 | [exit-code.txt](../../runs/W50/P100/20261230T071050Z-offline.oUyMGu/exit-code.txt) · [argv.sh](../../runs/W50/P100/20261230T071050Z-offline.oUyMGu/argv.sh) · [stdout.log](../../runs/W50/P100/20261230T071050Z-offline.oUyMGu/stdout.log) |
| 官方案例 | 通过 | [exit-code.txt](../../runs/W50/P100/20261230T070804Z-official.SSbeH6/exit-code.txt) · [argv.sh](../../runs/W50/P100/20261230T070804Z-official.SSbeH6/argv.sh) · [stdout.log](../../runs/W50/P100/20261230T070804Z-official.SSbeH6/stdout.log) |
| 上游测试 | 通过 | [exit-code.txt](../../runs/W50/P100/20261230T070716Z-upstream-test.mNjA4a/exit-code.txt) · [argv.sh](../../runs/W50/P100/20261230T070716Z-upstream-test.mNjA4a/argv.sh) · [stdout.log](../../runs/W50/P100/20261230T070716Z-upstream-test.mNjA4a/stdout.log) |
| 课程自动化 | 通过 | [exit-code.txt](../../runs/W50/P100/20261230T071510Z-contract.Tjr9Eb/exit-code.txt) · [argv.sh](../../runs/W50/P100/20261230T071510Z-contract.Tjr9Eb/argv.sh) · [stdout.log](../../runs/W50/P100/20261230T071510Z-contract.Tjr9Eb/stdout.log) |
| 静态源码检查 | 通过 | [上游入口与解析结果](SOURCE_INDEX.md) |

[SOURCE_MAP.md](SOURCE_MAP.md) · [EXPERIMENT.md](EXPERIMENT.md) · [source_scope.txt](source_scope.txt)

Newton 固定源码的 CPU 双摆完成默认 100 帧。114 个 CPU 上游用例与 224 个子测试通过，独立复跑两刚体位置和姿态序列的最大差为 0。
