# P131 leggedrobotics/rsl_rl 验收

W60，原记录 C14，仓库数字 ID 418503284。
固定 Git 提交 026172b0812488f79a937e567e883195624e36ff。完整浅检出。本地 117 个文件，固定 Git 树 117 个路径。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码检出 | 通过 | [上游身份](https://api.github.com/repos/leggedrobotics/rsl_rl) |
| 环境 | 通过 | [exit-code.txt](../../runs/W60/P131/20261230T065027Z-env.UEhnPF/exit-code.txt) · [stdout.log](../../runs/W60/P131/20261230T065027Z-env.UEhnPF/stdout.log) · [argv.sh](../../runs/W60/P131/20261230T065027Z-env.UEhnPF/argv.sh) |
| 源码分析 | 通过 | [SOURCE_MAP.md](../../analysis/P131/SOURCE_MAP.md) |
| 离线实验 | 通过 | [exit-code.txt](../../runs/W60/P131/20261230T065027Z-offline.gacUIV/exit-code.txt) · [stdout.log](../../runs/W60/P131/20261230T065027Z-offline.gacUIV/stdout.log) · [argv.sh](../../runs/W60/P131/20261230T065027Z-offline.gacUIV/argv.sh) |
| 官方案例 | 通过 | [exit-code.txt](../../runs/W60/P131/20261230T064422Z-official.mRkriH/exit-code.txt) · [stdout.log](../../runs/W60/P131/20261230T064422Z-official.mRkriH/stdout.log) · [argv.sh](../../runs/W60/P131/20261230T064422Z-official.mRkriH/argv.sh) |
| 上游测试 | 通过 | [exit-code.txt](../../runs/W60/P131/20261230T065027Z-upstream-test.2uhL53/exit-code.txt) · [stdout.log](../../runs/W60/P131/20261230T065027Z-upstream-test.2uhL53/stdout.log) · [argv.sh](../../runs/W60/P131/20261230T065027Z-upstream-test.2uhL53/argv.sh) |
| 课程自动化 | 通过 | [exit-code.txt](../../runs/W60/P131/20261230T065027Z-contract.H5O5Ji/exit-code.txt) · [stdout.log](../../runs/W60/P131/20261230T065027Z-contract.H5O5Ji/stdout.log) · [argv.sh](../../runs/W60/P131/20261230T065027Z-contract.H5O5Ji/argv.sh) |
| 静态源码检查 | 通过 | [上游入口与解析结果](SOURCE_INDEX.md) |

[SOURCE_MAP.md](SOURCE_MAP.md) · [ENV.md](ENV.md) · [EXPERIMENT.md](EXPERIMENT.md) · [source_scope.txt](source_scope.txt)

RSL-RL 6.1.0 固定源码在 CPU 完成 PPO 官方学习夹具 5 项，全套 297 项通过、12 项跳过，存储测试 42 项。课程两轮学习的同种子参数差为 0。
