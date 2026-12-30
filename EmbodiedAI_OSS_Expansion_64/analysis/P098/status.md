# P098 google-deepmind/dm_control 验收

W49，原记录 A03，仓库数字 ID 115744122。
固定 Git 提交 45eab8c8187dcc87cb460cceb336c6da6a363226。稀疏检出。本地 160 个文件，固定 Git 树 2483 个路径。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码检出 | 通过 | [上游身份](https://api.github.com/repos/google-deepmind/dm_control) |
| 环境 | 通过 | [exit-code.txt](../../runs/W49/P098/20261230T063120Z-env.jPvgEv/exit-code.txt) · [argv.sh](../../runs/W49/P098/20261230T063120Z-env.jPvgEv/argv.sh) · [commit.txt](../../runs/W49/P098/20261230T063120Z-env.jPvgEv/commit.txt) · [stdout.log](../../runs/W49/P098/20261230T063120Z-env.jPvgEv/stdout.log) |
| 源码分析 | 通过 | [SOURCE_MAP.md](../../analysis/P098/SOURCE_MAP.md) · [source_tree.txt](../../analysis/P098/source_tree.txt) |
| 离线实验 | 通过 | [exit-code.txt](../../runs/W49/P098/20261230T063121Z-offline.LqLq5c/exit-code.txt) · [argv.sh](../../runs/W49/P098/20261230T063121Z-offline.LqLq5c/argv.sh) · [commit.txt](../../runs/W49/P098/20261230T063121Z-offline.LqLq5c/commit.txt) · [stdout.log](../../runs/W49/P098/20261230T063121Z-offline.LqLq5c/stdout.log) · [stderr.log](../../runs/W49/P098/20261230T063121Z-offline.LqLq5c/stderr.log) |
| 官方案例 | 通过 | [exit-code.txt](../../runs/W49/P098/20261230T063121Z-official.PpF7mb/exit-code.txt) · [argv.sh](../../runs/W49/P098/20261230T063121Z-official.PpF7mb/argv.sh) · [commit.txt](../../runs/W49/P098/20261230T063121Z-official.PpF7mb/commit.txt) · [metrics.json](../../runs/W49/P098/20261230T063121Z-official.PpF7mb/metrics.json) · [stdout.log](../../runs/W49/P098/20261230T063121Z-official.PpF7mb/stdout.log) |
| 上游测试 | 通过 | [exit-code.txt](../../runs/W49/P098/20261230T063121Z-upstream-test.OIergy/exit-code.txt) · [argv.sh](../../runs/W49/P098/20261230T063121Z-upstream-test.OIergy/argv.sh) · [commit.txt](../../runs/W49/P098/20261230T063121Z-upstream-test.OIergy/commit.txt) · [stderr.log](../../runs/W49/P098/20261230T063121Z-upstream-test.OIergy/stderr.log) |
| 课程自动化 | 通过 | [exit-code.txt](../../runs/W49/P098/20261230T063122Z-contract.bH5EEp/exit-code.txt) · [argv.sh](../../runs/W49/P098/20261230T063122Z-contract.bH5EEp/argv.sh) · [commit.txt](../../runs/W49/P098/20261230T063122Z-contract.bH5EEp/commit.txt) · [stderr.log](../../runs/W49/P098/20261230T063122Z-contract.bH5EEp/stderr.log) |
| 静态源码检查 | 通过 | [上游入口与解析结果](SOURCE_INDEX.md) |

[README.md](README.md) · [SOURCE_MAP.md](SOURCE_MAP.md) · [ENV.md](ENV.md) · [EXPERIMENT.md](EXPERIMENT.md) · [LICENSE_REVIEW.md](LICENSE_REVIEW.md) · [source_scope.txt](source_scope.txt)

dm_control 1.0.54 与 MuJoCo 4.2.0 在 CPU 上完成官方 cartpole/balance 的 20 步，同种子逐样本一致。上游 4 项、离线 3 项、真实契约 2 项通过。审计稀疏检出 160/2483 条路径。
