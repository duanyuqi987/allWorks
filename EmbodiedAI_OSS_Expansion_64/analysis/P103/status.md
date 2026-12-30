# P103 gazebosim/gz-sim 验收

W50，原记录 A08，仓库数字 ID 255865265。
固定 Git 提交 1f03fd8b5c61b68361dd5a8ea42532873eae810a。稀疏检出。本地 160 个文件，固定 Git 树 1919 个路径。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码检出 | 通过 | [上游身份](https://api.github.com/repos/gazebosim/gz-sim) |
| 环境 | 通过 | [exit-code.txt](../../runs/W50/P103/20261230T063204Z-env.laj2Ac/exit-code.txt) · [argv.sh](../../runs/W50/P103/20261230T063204Z-env.laj2Ac/argv.sh) · [stdout.log](../../runs/W50/P103/20261230T063204Z-env.laj2Ac/stdout.log) |
| 源码分析 | 通过 | [SOURCE_MAP.md](../../analysis/P103/SOURCE_MAP.md) |
| 离线实验 | 通过 | [exit-code.txt](../../runs/W50/P103/20261230T063204Z-offline.LqZqPm/exit-code.txt) · [argv.sh](../../runs/W50/P103/20261230T063204Z-offline.LqZqPm/argv.sh) · [stdout.log](../../runs/W50/P103/20261230T063204Z-offline.LqZqPm/stdout.log) · [exit-code.txt](../../runs/W50/P103/20261230T063204Z-offline.TpFgLI/exit-code.txt) · [argv.sh](../../runs/W50/P103/20261230T063204Z-offline.TpFgLI/argv.sh) · [stdout.log](../../runs/W50/P103/20261230T063204Z-offline.TpFgLI/stdout.log) |
| 官方案例 | 通过 | [exit-code.txt](../../runs/W50/P103/20261230T063205Z-official.YOmi5Z/exit-code.txt) · [argv.sh](../../runs/W50/P103/20261230T063205Z-official.YOmi5Z/argv.sh) · [stdout.log](../../runs/W50/P103/20261230T063205Z-official.YOmi5Z/stdout.log) |
| 上游测试 | 待执行 | — |
| 课程自动化 | 通过 | [exit-code.txt](../../runs/W50/P103/20261230T063208Z-contract.nQAnpZ/exit-code.txt) · [argv.sh](../../runs/W50/P103/20261230T063208Z-contract.nQAnpZ/argv.sh) · [stdout.log](../../runs/W50/P103/20261230T063208Z-contract.nQAnpZ/stdout.log) · [bridge.log](../../runs/W50/P103/20261230T063208Z-contract.nQAnpZ/bridge.log) · [gazebo.log](../../runs/W50/P103/20261230T063208Z-contract.nQAnpZ/gazebo.log) |

[README.md](README.md) · [SOURCE_MAP.md](SOURCE_MAP.md) · [ENV.md](ENV.md) · [EXPERIMENT.md](EXPERIMENT.md) · [LICENSE_REVIEW.md](LICENSE_REVIEW.md) · [source_scope.txt](source_scope.txt)

Harmonic 8.16.0 稀疏检出与发行二进制匹配。官方 SDF 离屏启动通过。Humble 桥接验证时钟、同戳 TF 与里程计、前进和停车。7 个离线用例通过。

- 上游 C++ 集成测试与官方 SDF、课程 ROS 桥接分别记录。C++ 集成测试构建待执行。
