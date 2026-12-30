# P111 Farama-Foundation/Gymnasium-Robotics 验收

W52，原记录 A16，仓库数字 ID 421134917。
固定 Git 提交 88c1c3704d46e691f352af35b3d1d7f6deb1a822。稀疏检出。本地 156 个文件，固定 Git 树 408 个路径。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码检出 | 通过 | [上游身份](https://github.com/Farama-Foundation/Gymnasium-Robotics) |
| 环境 | 通过 | [exit-code.txt](../../runs/W52/P111/20261230T070316Z-env.opzDQ2/exit-code.txt) · [argv.sh](../../runs/W52/P111/20261230T070316Z-env.opzDQ2/argv.sh) · [stdout.log](../../runs/W52/P111/20261230T070316Z-env.opzDQ2/stdout.log) |
| 源码分析 | 通过 | [SOURCE_MAP.md](../../analysis/P111/SOURCE_MAP.md) |
| 离线实验 | 通过 | [exit-code.txt](../../runs/W52/P111/20261230T070944Z-offline.H8uZ7b/exit-code.txt) · [argv.sh](../../runs/W52/P111/20261230T070944Z-offline.H8uZ7b/argv.sh) · [stdout.log](../../runs/W52/P111/20261230T070944Z-offline.H8uZ7b/stdout.log) |
| 官方案例 | 通过 | [exit-code.txt](../../runs/W52/P111/20261230T070352Z-official.mXPlhv/exit-code.txt) · [argv.sh](../../runs/W52/P111/20261230T070352Z-official.mXPlhv/argv.sh) · [stdout.log](../../runs/W52/P111/20261230T070352Z-official.mXPlhv/stdout.log) |
| 上游测试 | 通过 | [exit-code.txt](../../runs/W52/P111/20261230T070620Z-upstream-test.y0IKiM/exit-code.txt) · [argv.sh](../../runs/W52/P111/20261230T070620Z-upstream-test.y0IKiM/argv.sh) · [stdout.log](../../runs/W52/P111/20261230T070620Z-upstream-test.y0IKiM/stdout.log) |
| 课程自动化 | 通过 | [exit-code.txt](../../runs/W52/P111/20261230T070352Z-contract.3IuUSX/exit-code.txt) · [argv.sh](../../runs/W52/P111/20261230T070352Z-contract.3IuUSX/argv.sh) · [stdout.log](../../runs/W52/P111/20261230T070352Z-contract.3IuUSX/stdout.log) |
| 静态源码检查 | 通过 | [上游入口与解析结果](SOURCE_INDEX.md) |

[SOURCE_MAP.md](SOURCE_MAP.md) · [EXPERIMENT.md](EXPERIMENT.md) · [source_scope.txt](source_scope.txt)

Gymnasium-Robotics 1.4.3 的 FetchReach-v4 原版环境实跑 50 步。课程终点误差 0.523 mm，同种子指标一致，所选上游 8 项测试通过。
