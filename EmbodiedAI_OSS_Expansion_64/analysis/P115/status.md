# P115 loco-3d/crocoddyl 验收

W54，原记录 B06，仓库数字 ID 190190517。
固定 Git 提交 1f691f05361e3778a51bf0a2237ce011299a5e01。稀疏检出。本地 160 个文件，固定 Git 树 1047 个路径。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码检出 | 通过 | [上游身份](https://api.github.com/repos/loco-3d/crocoddyl) |
| 环境 | 通过 | [exit-code.txt](../../runs/W54/P115/20261230T072048Z-env.uaah61/exit-code.txt) · [stdout.log](../../runs/W54/P115/20261230T072048Z-env.uaah61/stdout.log) · [argv.sh](../../runs/W54/P115/20261230T072048Z-env.uaah61/argv.sh) |
| 源码分析 | 通过 | [SOURCE_MAP.md](../../analysis/P115/SOURCE_MAP.md) |
| 离线实验 | 通过 | [exit-code.txt](../../runs/W54/P115/20261230T073003Z-offline.cRb7lm/exit-code.txt) · [stdout.log](../../runs/W54/P115/20261230T073003Z-offline.cRb7lm/stdout.log) · [argv.sh](../../runs/W54/P115/20261230T073003Z-offline.cRb7lm/argv.sh) |
| 官方案例 | 通过 | [exit-code.txt](../../runs/W54/P115/20261230T072659Z-official.Zt4pFx/exit-code.txt) · [stdout.log](../../runs/W54/P115/20261230T072659Z-official.Zt4pFx/stdout.log) · [argv.sh](../../runs/W54/P115/20261230T072659Z-official.Zt4pFx/argv.sh) |
| 上游测试 | 通过 | [exit-code.txt](../../runs/W54/P115/20261230T073249Z-upstream-test.pADvnK/exit-code.txt) · [stdout.log](../../runs/W54/P115/20261230T073249Z-upstream-test.pADvnK/stdout.log) · [argv.sh](../../runs/W54/P115/20261230T073249Z-upstream-test.pADvnK/argv.sh) |
| 课程自动化 | 通过 | [exit-code.txt](../../runs/W54/P115/20261230T073003Z-contract.d8k0bo/exit-code.txt) · [stdout.log](../../runs/W54/P115/20261230T073003Z-contract.d8k0bo/stdout.log) · [argv.sh](../../runs/W54/P115/20261230T073003Z-contract.d8k0bo/argv.sh) |
| 静态源码检查 | 通过 | [上游入口与解析结果](SOURCE_INDEX.md) |

[SOURCE_MAP.md](SOURCE_MAP.md) · [EXPERIMENT.md](EXPERIMENT.md) · [source_scope.txt](source_scope.txt)

Crocoddyl v3.2.1 LQR 基准含 100 个节点和 5 次 FDDP 求解，上游选例 2 项通过。课程离散方程、终态与复跑一致性均通过。devel 有新的绑定接口待配套二进制。
