# P126 chvmp/champ 验收

W58，原记录 C05，仓库数字 ID 186157988。
固定 Git 提交 7f7d91724dc9cae43d5c3868821f4f8b79877d1a。稀疏检出。本地 61 个文件，固定 Git 树 137 个路径。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码检出 | 通过 | [上游身份](https://api.github.com/repos/chvmp/champ) |
| 环境 | 通过 | [exit-code.txt](../../runs/W58/P126/20261230T073106Z-env.wRqTlD/exit-code.txt) · [stdout.log](../../runs/W58/P126/20261230T073106Z-env.wRqTlD/stdout.log) · [source-files.txt](../../runs/W58/P126/20261230T073105Z-build.0uQsQG/source-files.txt) · [stdout.log](../../runs/W58/P126/20261230T073106Z-build.TEdFtB/stdout.log) |
| 源码分析 | 通过 | [SOURCE_MAP.md](../../analysis/P126/SOURCE_MAP.md) · [source_scope.txt](../../analysis/P126/source_scope.txt) · [LICENSE_REVIEW.md](../../analysis/P126/LICENSE_REVIEW.md) |
| 离线实验 | 通过 | [exit-code.txt](../../runs/W58/P126/20261230T073112Z-offline.QP0eO0/exit-code.txt) · [stderr.log](../../runs/W58/P126/20261230T073112Z-offline.QP0eO0/stderr.log) |
| 官方案例 | 通过 | [exit-code.txt](../../runs/W58/P126/20261230T073113Z-official.zOMg99/exit-code.txt) · [metrics.json](../../runs/W58/P126/20261230T073113Z-official.zOMg99/metrics.json) · [launch.log](../../runs/W58/P126/20261230T073113Z-official.zOMg99/launch.log) |
| 上游测试 | 无独立测试 | [source_tree.txt](../../analysis/P126/source_tree.txt) · [EXPERIMENT.md](../../analysis/P126/EXPERIMENT.md) |
| 课程自动化 | 通过 | [exit-code.txt](../../runs/W58/P126/20261230T073118Z-contract.27ReCk/exit-code.txt) · [metrics.json](../../runs/W58/P126/20261230T073118Z-contract.27ReCk/metrics.json) · [verify.sh](../../labs/P126/verify.sh) |
| 静态源码检查 | 通过 | [上游入口与解析结果](SOURCE_INDEX.md) |

[README.md](README.md) · [SOURCE_MAP.md](SOURCE_MAP.md) · [ENV.md](ENV.md) · [EXPERIMENT.md](EXPERIMENT.md) · [LICENSE_REVIEW.md](LICENSE_REVIEW.md) · [source_scope.txt](source_scope.txt)

原版 CHAMP ROS 1 控制节点在隔离 Jammy 容器上使用官方 URDF 和配置，0.16 m/s 合成速度产生两种对角支撑相位及 12 路关节目标，停止后的关节残差为 0。4 个离线模型测试、4 个 libchamp 运动学与步态测试通过。默认源码的状态估计全量编译及 Gazebo、ROS 2 Humble 路线待独立验证。
