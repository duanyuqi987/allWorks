# P129 OpenQuadruped/spot_mini_mini 验收

W58，原记录 C08，仓库数字 ID 251706548。
固定 Git 提交 c7e4905be176c63fa0e68a09c177b937e916fa60。稀疏检出。本地 180 个文件，固定 Git 树 1358 个路径。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码检出 | 通过 | [上游身份](https://api.github.com/repos/OpenQuadruped/spot_mini_mini) |
| 环境 | 通过 | [exit-code.txt](../../runs/W58/P129/20261230T073048Z-env.HJBBRO/exit-code.txt) · [stdout.log](../../runs/W58/P129/20261230T073048Z-env.HJBBRO/stdout.log) · [argv.sh](../../runs/W58/P129/20261230T073048Z-env.HJBBRO/argv.sh) |
| 源码分析 | 通过 | [SOURCE_MAP.md](../../analysis/P129/SOURCE_MAP.md) |
| 离线实验 | 通过 | [exit-code.txt](../../runs/W58/P129/20261230T073048Z-offline.7l606B/exit-code.txt) · [stdout.log](../../runs/W58/P129/20261230T073048Z-offline.7l606B/stdout.log) · [argv.sh](../../runs/W58/P129/20261230T073048Z-offline.7l606B/argv.sh) |
| 官方案例 | 通过 | [exit-code.txt](../../runs/W58/P129/20261230T072833Z-official.XvWOrn/exit-code.txt) · [stdout.log](../../runs/W58/P129/20261230T072833Z-official.XvWOrn/stdout.log) · [argv.sh](../../runs/W58/P129/20261230T072833Z-official.XvWOrn/argv.sh) |
| 上游测试 | 无独立测试 | [EXPERIMENT.md](../../analysis/P129/EXPERIMENT.md) |
| 课程自动化 | 通过 | [exit-code.txt](../../runs/W58/P129/20261230T073003Z-contract.V6elJu/exit-code.txt) · [stdout.log](../../runs/W58/P129/20261230T073003Z-contract.V6elJu/stdout.log) · [argv.sh](../../runs/W58/P129/20261230T073003Z-contract.V6elJu/argv.sh) |
| 静态源码检查 | 通过 | [上游入口与解析结果](SOURCE_INDEX.md) |

[SOURCE_MAP.md](SOURCE_MAP.md) · [EXPERIMENT.md](EXPERIMENT.md) · [source_scope.txt](source_scope.txt)

原 Spot 类和固定 URDF 在 PyBullet DIRECT 运行站姿 100 步，12 路仿真电机、末态 4 个接触，重复基座高度误差 0。
