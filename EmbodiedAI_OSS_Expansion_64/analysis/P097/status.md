# P097 google-deepmind/mujoco_warp 验收

W49，原记录 A02，仓库数字 ID 950268214。
固定 Git 提交 f2d09aeae2b6350805e04937d64735ff13b1d26c。稀疏检出。本地 226 个文件，固定 Git 树 649 个路径。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码检出 | 通过 | [上游身份](https://api.github.com/repos/google-deepmind/mujoco_warp) |
| 环境 | 通过 | [exit-code.txt](../../runs/W49/P097/20261230T065646Z-env.HnkA33/exit-code.txt) · [argv.sh](../../runs/W49/P097/20261230T065646Z-env.HnkA33/argv.sh) · [stdout.log](../../runs/W49/P097/20261230T065646Z-env.HnkA33/stdout.log) |
| 源码分析 | 通过 | [SOURCE_MAP.md](../../analysis/P097/SOURCE_MAP.md) |
| 离线实验 | 通过 | [exit-code.txt](../../runs/W49/P097/20261230T070036Z-offline.6k1Jx9/exit-code.txt) · [argv.sh](../../runs/W49/P097/20261230T070036Z-offline.6k1Jx9/argv.sh) · [stdout.log](../../runs/W49/P097/20261230T070036Z-offline.6k1Jx9/stdout.log) |
| 官方案例 | 通过 | [exit-code.txt](../../runs/W49/P097/20261230T065741Z-official.anSVxs/exit-code.txt) · [argv.sh](../../runs/W49/P097/20261230T065741Z-official.anSVxs/argv.sh) · [stdout.log](../../runs/W49/P097/20261230T065741Z-official.anSVxs/stdout.log) |
| 上游测试 | 通过 | [exit-code.txt](../../runs/W49/P097/20261230T065646Z-upstream-test.FhqbWj/exit-code.txt) · [argv.sh](../../runs/W49/P097/20261230T065646Z-upstream-test.FhqbWj/argv.sh) · [stdout.log](../../runs/W49/P097/20261230T065646Z-upstream-test.FhqbWj/stdout.log) |
| 课程自动化 | 通过 | [exit-code.txt](../../runs/W49/P097/20261230T070036Z-contract.yWqDkr/exit-code.txt) · [argv.sh](../../runs/W49/P097/20261230T070036Z-contract.yWqDkr/argv.sh) · [stdout.log](../../runs/W49/P097/20261230T070036Z-contract.yWqDkr/stdout.log) |
| 静态源码检查 | 通过 | [上游入口与解析结果](SOURCE_INDEX.md) |

[SOURCE_MAP.md](SOURCE_MAP.md) · [ENV.md](ENV.md) · [EXPERIMENT.md](EXPERIMENT.md) · [source_scope.txt](source_scope.txt)

原版摆杆基准两世界各 16 步，数学测试 29 项通过。Warp CPU/CUDA 与原生 MuJoCo 的 qpos 最大差约 3.12e-7，批内世界差为 0。
