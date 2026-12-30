# P106 haosulab/SAPIEN 验收

W51，原记录 A11，仓库数字 ID 247581239。
固定 Git 提交 788fd0afb009ad48558ff1e51243cb92a1573c73。稀疏检出。本地 160 个文件，固定 Git 树 1557 个路径。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码检出 | 通过 | [上游身份](https://api.github.com/repos/haosulab/SAPIEN) |
| 环境 | 通过 | [exit-code.txt](../../runs/W51/P106/20261230T070900Z-env.2QW7xU/exit-code.txt) · [assets.sha256](../../runs/W51/P106/20261230T070900Z-env.2QW7xU/assets.sha256) · [exit-code.txt](../../runs/W51/P106/20261230T071200Z-env.Ysb13z/exit-code.txt) · [stdout.log](../../runs/W51/P106/20261230T071200Z-env.Ysb13z/stdout.log) |
| 源码分析 | 通过 | [SOURCE_MAP.md](../../analysis/P106/SOURCE_MAP.md) · [source-blobs.json](../../runs/W51/P106/20261230T071112Z-build.aVmb8V/source-blobs.json) |
| 离线实验 | 通过 | [exit-code.txt](../../runs/W51/P106/20261230T071454Z-offline.zTQKAB/exit-code.txt) · [argv.sh](../../runs/W51/P106/20261230T071454Z-offline.zTQKAB/argv.sh) · [metrics.json](../../runs/W51/P106/20261230T071454Z-offline.zTQKAB/metrics.json) |
| 官方案例 | 通过 | [exit-code.txt](../../runs/W51/P106/20261230T071355Z-official.YKXQ2R/exit-code.txt) · [argv.sh](../../runs/W51/P106/20261230T071355Z-official.YKXQ2R/argv.sh) · [metrics.json](../../runs/W51/P106/20261230T071355Z-official.YKXQ2R/metrics.json) · [sapien_offscreen.png](../../runs/W51/P106/20261230T071355Z-official.YKXQ2R/sapien_offscreen.png) |
| 上游测试 | 通过 | [exit-code.txt](../../runs/W51/P106/20261230T071214Z-upstream-test.2SbCHX/exit-code.txt) · [argv.sh](../../runs/W51/P106/20261230T071214Z-upstream-test.2SbCHX/argv.sh) · [stderr.log](../../runs/W51/P106/20261230T071214Z-upstream-test.2SbCHX/stderr.log) |
| 课程自动化 | 通过 | [exit-code.txt](../../runs/W51/P106/20261230T071454Z-contract.TMNhJ9/exit-code.txt) · [metrics.json](../../runs/W51/P106/20261230T071454Z-contract.TMNhJ9/metrics.json) · [exit-code.txt](../../runs/W51/P106/20261230T071454Z-contract.tokcEL/exit-code.txt) · [metrics.json](../../runs/W51/P106/20261230T071454Z-contract.tokcEL/metrics.json) · [exit-code.txt](../../runs/W51/P106/20261230T071454Z-contract.PpAAkR/exit-code.txt) · [negative.log](../../runs/W51/P106/20261230T071454Z-contract.PpAAkR/negative.log) |
| 静态源码检查 | 通过 | [上游入口与解析结果](SOURCE_INDEX.md) |

[README.md](README.md) · [SOURCE_MAP.md](SOURCE_MAP.md) · [ENV.md](ENV.md) · [EXPERIMENT.md](EXPERIMENT.md) · [LICENSE_REVIEW.md](LICENSE_REVIEW.md) · [source_scope.txt](source_scope.txt)

SAPIEN 3.0.3 原版离屏示例用 Mesa llvmpipe 生成 128×128 RGB，六项 CPU 上游单测通过。课程滑轨十组目标最大误差 0.471 mm，落地球心高 0.05 m，RGB-D 内外参与合成几何一致，越界输入按预期拒绝。
