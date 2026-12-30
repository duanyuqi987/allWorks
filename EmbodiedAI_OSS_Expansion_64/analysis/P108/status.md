# P108 ARISE-Initiative/robosuite 验收

W52，原记录 A13，仓库数字 ID 154626012。
固定 Git 提交 5ce6643f3092639d08f7b0f90ed1c6a84f50552c。稀疏检出。本地 160 个文件，固定 Git 树 1342 个路径。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码检出 | 通过 | [上游身份](https://api.github.com/repos/ARISE-Initiative/robosuite) |
| 环境 | 通过 | [exit-code.txt](../../runs/W52/P108/20261230T064932Z-env.IeDFNf/exit-code.txt) · [argv.sh](../../runs/W52/P108/20261230T064932Z-env.IeDFNf/argv.sh) · [result.json](../../runs/W52/P108/20261230T064932Z-env.IeDFNf/result.json) · [mounts.txt](../../runs/W52/P108/20261230T064932Z-env.IeDFNf/mounts.txt) |
| 源码分析 | 通过 | [SOURCE_MAP.md](../../analysis/P108/SOURCE_MAP.md) |
| 离线实验 | 通过 | [exit-code.txt](../../runs/W52/P108/20261230T064932Z-offline.JuegAt/exit-code.txt) · [argv.sh](../../runs/W52/P108/20261230T064932Z-offline.JuegAt/argv.sh) · [stderr.log](../../runs/W52/P108/20261230T064932Z-offline.JuegAt/stderr.log) |
| 官方案例 | 通过 | [exit-code.txt](../../runs/W52/P108/20261230T065147Z-official.d0CG5g/exit-code.txt) · [argv.sh](../../runs/W52/P108/20261230T065147Z-official.d0CG5g/argv.sh) · [result.json](../../runs/W52/P108/20261230T065147Z-official.d0CG5g/result.json) · [trajectory.json](../../runs/W52/P108/20261230T065147Z-official.d0CG5g/trajectory.json) |
| 上游测试 | 通过 | [exit-code.txt](../../runs/W52/P108/20261230T065247Z-upstream-test.NujyvT/exit-code.txt) · [argv.sh](../../runs/W52/P108/20261230T065247Z-upstream-test.NujyvT/argv.sh) · [stdout.log](../../runs/W52/P108/20261230T065247Z-upstream-test.NujyvT/stdout.log) · [test-source.txt](../../runs/W52/P108/20261230T065247Z-upstream-test.NujyvT/test-source.txt) |
| 课程自动化 | 通过 | [exit-code.txt](../../runs/W52/P108/20261230T065151Z-contract.AXVFzS/exit-code.txt) · [argv.sh](../../runs/W52/P108/20261230T065151Z-contract.AXVFzS/argv.sh) · [result.json](../../runs/W52/P108/20261230T065151Z-contract.AXVFzS/result.json) · [trajectory.json](../../runs/W52/P108/20261230T065151Z-contract.AXVFzS/trajectory.json) |
| 静态源码检查 | 通过 | [上游入口与解析结果](SOURCE_INDEX.md) |

[README.md](README.md) · [SOURCE_MAP.md](SOURCE_MAP.md) · [ENV.md](ENV.md) · [EXPERIMENT.md](EXPERIMENT.md) · [LICENSE_REVIEW.md](LICENSE_REVIEW.md) · [source_scope.txt](source_scope.txt)

Robosuite v1.5.0 的公开 PickPlaceCan 运行 6 步，7 维动作，0.30 s。课程状态回放最大绝对差 2.75 × 10⁻¹³，畸形维度被拒绝。固定检出与 v1.5.0 共用的原版 Lift 回放脚本通过 100 步逐元素精确比较。离线六项通过。

- 固定检出 1.5.2 已分析并解析，运行用于 Robosuite v1.5.0 和 MuJoCo 3.2.6。1.5.2 要求 MuJoCo >=3.3.0，完整新版本运行待验证。
- 短动作序列到达回合时限，放置成功条件未满足。
