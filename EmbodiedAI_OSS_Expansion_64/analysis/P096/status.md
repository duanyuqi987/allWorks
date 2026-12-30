# P096 google-deepmind/mujoco 验收

W49，原记录 A01，仓库数字 ID 400501136。
固定 Git 提交 de0e1b204e988a2a014e24dcf17883f272fc119c。稀疏检出。本地 160 个文件，固定 Git 树 2553 个路径。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码检出 | 通过 | [上游身份](https://api.github.com/repos/google-deepmind/mujoco) |
| 环境 | 通过 | [exit-code.txt](../../runs/W49/P096/20261230T063120Z-env.G6Nsju/exit-code.txt) · [argv.sh](../../runs/W49/P096/20261230T063120Z-env.G6Nsju/argv.sh) · [commit.txt](../../runs/W49/P096/20261230T063120Z-env.G6Nsju/commit.txt) · [stdout.log](../../runs/W49/P096/20261230T063120Z-env.G6Nsju/stdout.log) |
| 源码分析 | 通过 | [SOURCE_MAP.md](../../analysis/P096/SOURCE_MAP.md) · [source_tree.txt](../../analysis/P096/source_tree.txt) |
| 离线实验 | 通过 | [exit-code.txt](../../runs/W49/P096/20261230T063121Z-offline.XhYw5Y/exit-code.txt) · [argv.sh](../../runs/W49/P096/20261230T063121Z-offline.XhYw5Y/argv.sh) · [commit.txt](../../runs/W49/P096/20261230T063121Z-offline.XhYw5Y/commit.txt) · [stdout.log](../../runs/W49/P096/20261230T063121Z-offline.XhYw5Y/stdout.log) · [stderr.log](../../runs/W49/P096/20261230T063121Z-offline.XhYw5Y/stderr.log) |
| 官方案例 | 通过 | [exit-code.txt](../../runs/W49/P096/20261230T063121Z-official.92yEOr/exit-code.txt) · [argv.sh](../../runs/W49/P096/20261230T063121Z-official.92yEOr/argv.sh) · [commit.txt](../../runs/W49/P096/20261230T063121Z-official.92yEOr/commit.txt) · [metrics.json](../../runs/W49/P096/20261230T063121Z-official.92yEOr/metrics.json) · [stdout.log](../../runs/W49/P096/20261230T063121Z-official.92yEOr/stdout.log) |
| 上游测试 | 通过 | [exit-code.txt](../../runs/W49/P096/20261230T063121Z-upstream-test.XPR3Hy/exit-code.txt) · [argv.sh](../../runs/W49/P096/20261230T063121Z-upstream-test.XPR3Hy/argv.sh) · [commit.txt](../../runs/W49/P096/20261230T063121Z-upstream-test.XPR3Hy/commit.txt) · [stderr.log](../../runs/W49/P096/20261230T063121Z-upstream-test.XPR3Hy/stderr.log) |
| 课程自动化 | 通过 | [exit-code.txt](../../runs/W49/P096/20261230T063121Z-contract.ZDmdoW/exit-code.txt) · [argv.sh](../../runs/W49/P096/20261230T063121Z-contract.ZDmdoW/argv.sh) · [commit.txt](../../runs/W49/P096/20261230T063121Z-contract.ZDmdoW/commit.txt) · [stderr.log](../../runs/W49/P096/20261230T063121Z-contract.ZDmdoW/stderr.log) · [cpp_metrics.json](../../runs/W49/P096/20261230T063121Z-contract.ZDmdoW/cpp_metrics.json) |
| 静态源码检查 | 通过 | [上游入口与解析结果](SOURCE_INDEX.md) |

[README.md](README.md) · [SOURCE_MAP.md](SOURCE_MAP.md) · [ENV.md](ENV.md) · [EXPERIMENT.md](EXPERIMENT.md) · [LICENSE_REVIEW.md](LICENSE_REVIEW.md) · [source_scope.txt](source_scope.txt)

MuJoCo 4.2.0 在 CPU 上完成官方 humanoid 的 50 步、自由落体接触、Euler 与 RK4 能量对照和 MJCF/URDF 等价验证。上游 8 项，离线 4 项，真实契约 4 项及 C++ 对照通过。审计稀疏检出 160/2553 条路径。
