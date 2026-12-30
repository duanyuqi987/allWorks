# P107 mani-skill/ManiSkill 验收

W51，原记录 A12，仓库数字 ID 520357130。
固定 Git 提交 62ff3a5896b4d5b4cf0ac4c8d79afe600c9404a3。稀疏检出。本地 160 个文件，固定 Git 树 1490 个路径。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码检出 | 通过 | [上游身份](https://api.github.com/repos/mani-skill/ManiSkill) |
| 环境 | 通过 | [exit-code.txt](../../runs/W51/P107/20261230T071753Z-env.ZUUY8l/exit-code.txt) · [assets.sha256](../../runs/W51/P107/20261230T071753Z-env.ZUUY8l/assets.sha256) · [exit-code.txt](../../runs/W51/P107/20261230T072241Z-env.NcBe4B/exit-code.txt) · [stdout.log](../../runs/W51/P107/20261230T072241Z-env.NcBe4B/stdout.log) · [exit-code.txt](../../runs/W51/P107/20261230T072850Z-env.MnUyPX/exit-code.txt) · [stdout.log](../../runs/W51/P107/20261230T072850Z-env.MnUyPX/stdout.log) |
| 源码分析 | 通过 | [SOURCE_MAP.md](../../analysis/P107/SOURCE_MAP.md) · [source-blobs.json](../../runs/W51/P107/20261230T072241Z-build.rHyisM/source-blobs.json) · [assets-bounds.json](../../runs/W51/P107/20261230T072301Z-build.ere9l3/assets-bounds.json) |
| 离线实验 | 通过 | [exit-code.txt](../../runs/W51/P107/20261230T072627Z-offline.uqhO26/exit-code.txt) · [argv.sh](../../runs/W51/P107/20261230T072627Z-offline.uqhO26/argv.sh) · [metrics.json](../../runs/W51/P107/20261230T072627Z-offline.uqhO26/metrics.json) |
| 官方案例 | 通过 | [exit-code.txt](../../runs/W51/P107/20261230T072314Z-official.tNHlIL/exit-code.txt) · [argv.sh](../../runs/W51/P107/20261230T072314Z-official.tNHlIL/argv.sh) · [stdout.log](../../runs/W51/P107/20261230T072314Z-official.tNHlIL/stdout.log) · [exit-code.txt](../../runs/W51/P107/20261230T073052Z-official.w9TlCn/exit-code.txt) · [metrics.json](../../runs/W51/P107/20261230T073052Z-official.w9TlCn/metrics.json) · [pick-cube.h5](../../runs/W51/P107/20261230T073052Z-official.w9TlCn/trajectory/pick-cube.h5) |
| 上游测试 | 通过 | [exit-code.txt](../../runs/W51/P107/20261230T072520Z-upstream-test.dBNPL8/exit-code.txt) · [argv.sh](../../runs/W51/P107/20261230T072520Z-upstream-test.dBNPL8/argv.sh) · [stdout.log](../../runs/W51/P107/20261230T072520Z-upstream-test.dBNPL8/stdout.log) |
| 课程自动化 | 通过 | [exit-code.txt](../../runs/W51/P107/20261230T072520Z-contract.BQscDR/exit-code.txt) · [metrics.json](../../runs/W51/P107/20261230T072520Z-contract.BQscDR/metrics.json) · [exit-code.txt](../../runs/W51/P107/20261230T072520Z-contract.ZaMAGO/exit-code.txt) · [stdout.log](../../runs/W51/P107/20261230T072520Z-contract.ZaMAGO/stdout.log) |
| 静态源码检查 | 通过 | [上游入口与解析结果](SOURCE_INDEX.md) |

[README.md](README.md) · [SOURCE_MAP.md](SOURCE_MAP.md) · [ENV.md](ENV.md) · [EXPERIMENT.md](EXPERIMENT.md) · [LICENSE_REVIEW.md](LICENSE_REVIEW.md) · [source_scope.txt](source_scope.txt)

固定源码 PickCube 随机动作在 CPU 跑完 50 步，课程状态恢复、离屏 RGB-D 和 19 项原版测试通过。独立 NumPy 1.26.4 环境的官方规划在第 74 步满足摆放条件，超过默认 50 步时限，HDF5 动作和状态已回读。
