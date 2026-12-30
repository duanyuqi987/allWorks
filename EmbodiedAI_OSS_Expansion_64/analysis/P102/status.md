# P102 cyberbotics/webots 验收

W50，原记录 A07，仓库数字 ID 156228018。
固定 Git 提交 c6793d8f7230a311c4bc2a3101d9f1a8bc0aa01b。稀疏检出。本地 160 个文件，固定 Git 树 13018 个路径。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码检出 | 通过 | [上游身份](https://api.github.com/repos/cyberbotics/webots) |
| 环境 | 通过 | [exit-code.txt](../../runs/W50/P102/20261230T063204Z-env.ejEwU0/exit-code.txt) · [argv.sh](../../runs/W50/P102/20261230T063204Z-env.ejEwU0/argv.sh) · [stdout.log](../../runs/W50/P102/20261230T063204Z-env.ejEwU0/stdout.log) |
| 源码分析 | 通过 | [SOURCE_MAP.md](../../analysis/P102/SOURCE_MAP.md) |
| 离线实验 | 通过 | [exit-code.txt](../../runs/W50/P102/20261230T063204Z-offline.qhblsT/exit-code.txt) · [argv.sh](../../runs/W50/P102/20261230T063204Z-offline.qhblsT/argv.sh) · [stdout.log](../../runs/W50/P102/20261230T063204Z-offline.qhblsT/stdout.log) · [exit-code.txt](../../runs/W50/P102/20261230T063204Z-offline.fhno8R/exit-code.txt) · [argv.sh](../../runs/W50/P102/20261230T063204Z-offline.fhno8R/argv.sh) · [stdout.log](../../runs/W50/P102/20261230T063204Z-offline.fhno8R/stdout.log) |
| 官方案例 | 受阻 | [stdout.log](../../envs/P102/official-preflight.yQI5iP/stdout.log) |
| 上游测试 | 待执行 | — |
| 课程自动化 | 通过 | [exit-code.txt](../../runs/W50/P102/20261230T063205Z-contract.qhF6gf/exit-code.txt) · [argv.sh](../../runs/W50/P102/20261230T063205Z-contract.qhF6gf/argv.sh) · [stdout.log](../../runs/W50/P102/20261230T063205Z-contract.qhF6gf/stdout.log) · [metrics.json](../../runs/W50/P102/20261230T063205Z-contract.qhF6gf/metrics.json) · [odometry.csv](../../runs/W50/P102/20261230T063205Z-contract.qhF6gf/odometry.csv) |

[README.md](README.md) · [SOURCE_MAP.md](SOURCE_MAP.md) · [ENV.md](ENV.md) · [EXPERIMENT.md](EXPERIMENT.md) · [LICENSE_REVIEW.md](LICENSE_REVIEW.md) · [source_scope.txt](source_scope.txt)

R2025a 稀疏检出。Webots 软件渲染和差速车 L1 通过。190 个同步样本，干净与加噪 RMSE 分别约 0.0013 mm 和 5.46 mm。6 个离线用例通过。

- 发行包自带 position_sensor 世界引用外部 PROTO，隔离原样预跑未能加载这些几何资源。
