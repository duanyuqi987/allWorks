# P133 nasa-jpl/rosa 验收

W61，原记录 D02，仓库数字 ID 838528318。
固定 Git 提交 ec777da5905aa1d6f78dda92cdc0b8172a328445。稀疏检出。本地 46 个文件，固定 Git 树 50 个路径。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码检出 | 通过 | [上游身份](https://github.com/nasa-jpl/rosa) |
| 环境 | 通过 | [exit-code.txt](../../runs/W61/P133/20261230T073407Z-env.gzEn22/exit-code.txt) · [argv.sh](../../runs/W61/P133/20261230T073407Z-env.gzEn22/argv.sh) · [stdout.log](../../runs/W61/P133/20261230T073407Z-env.gzEn22/stdout.log) · [ros-sample.yaml](../../runs/W61/P133/20261230T073407Z-env.gzEn22/ros-sample.yaml) · [isolation.txt](../../runs/W61/P133/20261230T073407Z-env.gzEn22/isolation.txt) |
| 源码分析 | 通过 | [SOURCE_MAP.md](../../analysis/P133/SOURCE_MAP.md) |
| 离线实验 | 通过 | [exit-code.txt](../../runs/W61/P133/20261230T072908Z-offline.uTIdo6/exit-code.txt) · [argv.sh](../../runs/W61/P133/20261230T072908Z-offline.uTIdo6/argv.sh) · [stderr.log](../../runs/W61/P133/20261230T072908Z-offline.uTIdo6/stderr.log) |
| 官方案例 | 通过 | [exit-code.txt](../../runs/W61/P133/20261230T073407Z-official.2vfqFj/exit-code.txt) · [argv.sh](../../runs/W61/P133/20261230T073407Z-official.2vfqFj/argv.sh) · [rosa-result.json](../../runs/W61/P133/20261230T073407Z-official.2vfqFj/rosa-result.json) · [stdout.log](../../runs/W61/P133/20261230T073407Z-official.2vfqFj/stdout.log) |
| 上游测试 | 通过 | [exit-code.txt](../../runs/W61/P133/20261230T073407Z-upstream-test.WCIyDw/exit-code.txt) · [argv.sh](../../runs/W61/P133/20261230T073407Z-upstream-test.WCIyDw/argv.sh) · [stdout.log](../../runs/W61/P133/20261230T073407Z-upstream-test.WCIyDw/stdout.log) |
| 课程自动化 | 通过 | [exit-code.txt](../../runs/W61/P133/20261230T073407Z-contract.pUUcWA/exit-code.txt) · [argv.sh](../../runs/W61/P133/20261230T073407Z-contract.pUUcWA/argv.sh) · [rosa-result.json](../../runs/W61/P133/20261230T073407Z-contract.pUUcWA/rosa-result.json) · [stdout.log](../../runs/W61/P133/20261230T073407Z-contract.pUUcWA/stdout.log) |
| 静态源码检查 | 通过 | [上游入口与解析结果](SOURCE_INDEX.md) |

[README.md](README.md) · [SOURCE_MAP.md](SOURCE_MAP.md) · [ENV.md](ENV.md) · [EXPERIMENT.md](EXPERIMENT.md) · [LICENSE_REVIEW.md](LICENSE_REVIEW.md) · [source_scope.txt](source_scope.txt)

固定 ROSA 1.0.11 通过 Humble CLI 查询虚拟传感器的节点、接口和发布者，读取 21.75 °C。原 ROSA 执行器通过本地脚本模型跑通三项只读调用，拒绝未注册的发布工具。上游测试 95 通过，1 跳过，2 未选，独立离线七项通过。

- 模型调用使用确定性本地脚本。外部 OpenAI、Anthropic 或 Ollama 服务、原生 rclpy 实机链路均未纳入本次验收。
