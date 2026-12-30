# P130 unitreerobotics/unitree_mujoco 验收

W59，原记录 C10，仓库数字 ID 423362956。
固定 Git 提交 1eb6642e3f3fdfb7fb13a9794fd6a2dd93ea0e7d。稀疏检出。本地 68 个文件，固定 Git 树 718 个路径。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码检出 | 通过 | [上游身份](https://api.github.com/repos/unitreerobotics/unitree_mujoco) |
| 环境 | 通过 | [exit-code.txt](../../runs/W59/P130/20261230T072247Z-env.eEufgr/exit-code.txt) · [stdout.log](../../runs/W59/P130/20261230T072247Z-env.eEufgr/stdout.log) · [model-files.txt](../../runs/W59/P130/20261230T072246Z-build.xwAF87/model-files.txt) · [ldd.txt](../../runs/W59/P130/20261230T072248Z-build.xKLcpF/ldd.txt) · [stdout.log](../../runs/W59/P130/20261230T072305Z-build.kGgrog/stdout.log) |
| 源码分析 | 通过 | [SOURCE_MAP.md](../../analysis/P130/SOURCE_MAP.md) · [source_scope.txt](../../analysis/P130/source_scope.txt) · [LICENSE_REVIEW.md](../../analysis/P130/LICENSE_REVIEW.md) |
| 离线实验 | 通过 | [exit-code.txt](../../runs/W59/P130/20261230T072247Z-offline.qTYQGy/exit-code.txt) · [stderr.log](../../runs/W59/P130/20261230T072247Z-offline.qTYQGy/stderr.log) |
| 官方案例 | 通过 | [exit-code.txt](../../runs/W59/P130/20261230T072247Z-official.iDm8Fk/exit-code.txt) · [metrics.json](../../runs/W59/P130/20261230T072247Z-official.iDm8Fk/metrics.json) |
| 上游测试 | 通过 | [exit-code.txt](../../runs/W59/P130/20261230T072306Z-upstream-test.Lf2Hpa/exit-code.txt) · [stdout.log](../../runs/W59/P130/20261230T072306Z-upstream-test.Lf2Hpa/stdout.log) · [upstream-dds.json](../../runs/W59/P130/20261230T072306Z-upstream-test.Lf2Hpa/upstream-dds.json) · [upstream-test-blob.txt](../../runs/W59/P130/20261230T072306Z-upstream-test.Lf2Hpa/upstream-test-blob.txt) · [original-example-stop-code.txt](../../runs/W59/P130/20261230T072306Z-upstream-test.Lf2Hpa/original-example-stop-code.txt) |
| 课程自动化 | 通过 | [exit-code.txt](../../runs/W59/P130/20261230T072303Z-contract.22n4eE/exit-code.txt) · [go2-dds.json](../../runs/W59/P130/20261230T072303Z-contract.22n4eE/go2-dds.json) · [g1-dds.json](../../runs/W59/P130/20261230T072303Z-contract.22n4eE/g1-dds.json) · [verify.sh](../../labs/P130/verify.sh) |
| 静态源码检查 | 通过 | [上游入口与解析结果](SOURCE_INDEX.md) |

[README.md](README.md) · [SOURCE_MAP.md](SOURCE_MAP.md) · [ENV.md](ENV.md) · [EXPERIMENT.md](EXPERIMENT.md) · [LICENSE_REVIEW.md](LICENSE_REVIEW.md) · [source_scope.txt](source_scope.txt)

GO2 与 G1 两份默认官方场景各完成 100 个 CPU 物理步并分别核对 12/29 路执行器，4 个离线用例通过。原版 Go2Bridge/G1Bridge 在独立回环用真实 DDS 验证 0.125 N·m 虚拟命令及关节状态，最大回读绝对误差低于 1.3e-7。原版 Python 示例跨进程读取虚拟位置与 IMU，发送的 12 路命令均在同一回环由 Go2Bridge 接收。
