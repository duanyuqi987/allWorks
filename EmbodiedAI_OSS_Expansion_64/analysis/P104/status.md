# P104 RobotLocomotion/drake 验收

W51，原记录 A09，仓库数字 ID 16256144。
固定 Git 提交 778ac9e2147ae4b9053db8489196f9d38cd5d9ad。稀疏检出。本地 160 个文件，固定 Git 树 5520 个路径。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码检出 | 通过 | [上游身份](https://api.github.com/repos/RobotLocomotion/drake) |
| 环境 | 通过 | [exit-code.txt](../../runs/W51/P104/20261230T063219Z-env.iY7OYI/exit-code.txt) · [argv.sh](../../runs/W51/P104/20261230T063219Z-env.iY7OYI/argv.sh) · [stdout.log](../../runs/W51/P104/20261230T063219Z-env.iY7OYI/stdout.log) |
| 源码分析 | 通过 | [SOURCE_MAP.md](../../analysis/P104/SOURCE_MAP.md) · [source_scope.txt](../../analysis/P104/source_scope.txt) |
| 离线实验 | 通过 | [exit-code.txt](../../runs/W51/P104/20261230T063219Z-offline.iQsSPG/exit-code.txt) · [argv.sh](../../runs/W51/P104/20261230T063219Z-offline.iQsSPG/argv.sh) · [stdout.log](../../runs/W51/P104/20261230T063219Z-offline.iQsSPG/stdout.log) |
| 官方案例 | 通过 | [exit-code.txt](../../runs/W51/P104/20261230T063233Z-official.gW73Hi/exit-code.txt) · [argv.sh](../../runs/W51/P104/20261230T063233Z-official.gW73Hi/argv.sh) · [stdout.log](../../runs/W51/P104/20261230T063233Z-official.gW73Hi/stdout.log) · [stderr.log](../../runs/W51/P104/20261230T063233Z-official.gW73Hi/stderr.log) · [exit-code.txt](../../runs/W51/P104/20261230T063233Z-official.qTxGZW/exit-code.txt) · [argv.sh](../../runs/W51/P104/20261230T063233Z-official.qTxGZW/argv.sh) · [stdout.log](../../runs/W51/P104/20261230T063233Z-official.qTxGZW/stdout.log) |
| 上游测试 | 通过 | [exit-code.txt](../../runs/W51/P104/20261230T063233Z-upstream-test.l5MXCJ/exit-code.txt) · [argv.sh](../../runs/W51/P104/20261230T063233Z-upstream-test.l5MXCJ/argv.sh) · [stderr.log](../../runs/W51/P104/20261230T063233Z-upstream-test.l5MXCJ/stderr.log) |
| 课程自动化 | 通过 | [exit-code.txt](../../runs/W51/P104/20261230T063219Z-contract.wpRlYc/exit-code.txt) · [argv.sh](../../runs/W51/P104/20261230T063219Z-contract.wpRlYc/argv.sh) · [stderr.log](../../runs/W51/P104/20261230T063219Z-contract.wpRlYc/stderr.log) |
| 静态源码检查 | 通过 | [上游入口与解析结果](SOURCE_INDEX.md) |

[README.md](README.md) · [SOURCE_MAP.md](SOURCE_MAP.md) · [ENV.md](ENV.md) · [EXPERIMENT.md](EXPERIMENT.md) · [LICENSE_REVIEW.md](LICENSE_REVIEW.md) · [source_scope.txt](source_scope.txt)

Drake v1.51.1 固定发行源码稀疏检出，CPU 官方摆杆样例和六项上游测试通过。SDK 对照角度误差 6.31e-5 rad，AutoDiff 与解析梯度一致，OSQP 有界力矩解为 0.2 N·m。
