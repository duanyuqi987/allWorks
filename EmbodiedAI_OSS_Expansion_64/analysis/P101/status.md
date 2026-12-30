# P101 isaac-sim/IsaacSim 验收

W50，原记录 A06，仓库数字 ID 992179916。
固定 Git 提交 ad7eb074b8a3e46ba52ab48dd655369119a9d12c。稀疏检出。本地 160 个文件，固定 Git 树 8851 个路径。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码检出 | 通过 | [上游身份](https://api.github.com/repos/isaac-sim/IsaacSim) |
| 环境 | 通过 | [exit-code.txt](../../runs/W50/P101/20261230T070812Z-env.Pd0DIo/exit-code.txt) · [stdout.log](../../runs/W50/P101/20261230T070812Z-env.Pd0DIo/stdout.log) |
| 源码分析 | 通过 | [SOURCE_MAP.md](../../analysis/P101/SOURCE_MAP.md) · [source_scope.txt](../../analysis/P101/source_scope.txt) · [LICENSE_REVIEW.md](../../analysis/P101/LICENSE_REVIEW.md) |
| 离线实验 | 通过 | [exit-code.txt](../../runs/W50/P101/20261230T070813Z-offline.HnPc9I/exit-code.txt) · [stderr.log](../../runs/W50/P101/20261230T070813Z-offline.HnPc9I/stderr.log) |
| 官方案例 | 通过 | [exit-code.txt](../../runs/W50/P101/20261230T070813Z-official.I9vt9x/exit-code.txt) · [example-blob.txt](../../runs/W50/P101/20261230T070813Z-official.I9vt9x/example-blob.txt) · [stdout.log](../../runs/W50/P101/20261230T070813Z-official.I9vt9x/stdout.log) |
| 上游测试 | 通过 | [exit-code.txt](../../runs/W50/P101/20261230T070821Z-upstream-test.X9Gkvs/exit-code.txt) · [metrics.json](../../runs/W50/P101/20261230T070821Z-upstream-test.X9Gkvs/metrics.json) |
| 课程自动化 | 通过 | [exit-code.txt](../../runs/W50/P101/20261230T070816Z-contract.kpyx1X/exit-code.txt) · [metrics.json](../../runs/W50/P101/20261230T070816Z-contract.kpyx1X/metrics.json) · [trace.json](../../runs/W50/P101/20261230T070816Z-contract.kpyx1X/trace.json) · [verify.sh](../../labs/P101/verify.sh) |
| 静态源码检查 | 通过 | [上游入口与解析结果](SOURCE_INDEX.md) |

[README.md](README.md) · [SOURCE_MAP.md](SOURCE_MAP.md) · [ENV.md](ENV.md) · [EXPERIMENT.md](EXPERIMENT.md) · [LICENSE_REVIEW.md](LICENSE_REVIEW.md) · [source_scope.txt](source_scope.txt)

固定 6.3 Git 提交的官方原版 Hello World 在 Isaac Sim 4.5.0.0 完成 100 次 Kit 更新。CPU PhysX 合成立方体完成 240 步，首次触地 0.5083 s，末段平均支撑力 9.8100 N。4 个离线测试和 4.5 发行包里 2 个上游仿真上下文测试通过。6.3 二进制匹配运行及传感器和桥接用例待验证。
