# P102 cyberbotics/webots 验收

W50，原记录 A07，仓库数字 ID 156228018。
固定 Git 提交 c6793d8f7230a311c4bc2a3101d9f1a8bc0aa01b。稀疏检出。本地 160 个文件，固定 Git 树 13018 个路径。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码检出 | 通过 | [上游身份](https://api.github.com/repos/cyberbotics/webots) |
| 环境 | 通过 | [exit-code.txt](../../runs/W50/P102/20261230T063204Z-env.ejEwU0/exit-code.txt) · [argv.sh](../../runs/W50/P102/20261230T063204Z-env.ejEwU0/argv.sh) · [stdout.log](../../runs/W50/P102/20261230T063204Z-env.ejEwU0/stdout.log) |
| 源码分析 | 通过 | [SOURCE_MAP.md](../../analysis/P102/SOURCE_MAP.md) |
| 离线实验 | 通过 | [exit-code.txt](../../runs/W50/P102/20261230T063204Z-offline.qhblsT/exit-code.txt) · [argv.sh](../../runs/W50/P102/20261230T063204Z-offline.qhblsT/argv.sh) · [stdout.log](../../runs/W50/P102/20261230T063204Z-offline.qhblsT/stdout.log) · [exit-code.txt](../../runs/W50/P102/20261230T063204Z-offline.fhno8R/exit-code.txt) · [argv.sh](../../runs/W50/P102/20261230T063204Z-offline.fhno8R/argv.sh) · [stdout.log](../../runs/W50/P102/20261230T063204Z-offline.fhno8R/stdout.log) |
| 官方案例 | 通过 | [exit-code.txt](../../runs/W50/P102/20261230T063738Z-official.VS1NTB/exit-code.txt) · [argv.sh](../../runs/W50/P102/20261230T063738Z-official.VS1NTB/argv.sh) · [stdout.log](../../runs/W50/P102/20261230T063738Z-official.VS1NTB/stdout.log) · [official.log](../../runs/W50/P102/20261230T063738Z-official.VS1NTB/official.log) · [world-localization.patch](../../runs/W50/P102/20261230T063738Z-official.VS1NTB/world-localization.patch) · [official-process-exit-code.txt](../../runs/W50/P102/20261230T063738Z-official.VS1NTB/official-process-exit-code.txt) · [upstream-asset-blobs.txt](../../runs/W50/P102/20261230T063738Z-official.VS1NTB/upstream-asset-blobs.txt) |
| 上游测试 | 通过 | [exit-code.txt](../../runs/W50/P102/20261230T064059Z-upstream-test.96YfAz/exit-code.txt) · [argv.sh](../../runs/W50/P102/20261230T064059Z-upstream-test.96YfAz/argv.sh) · [stdout.log](../../runs/W50/P102/20261230T064059Z-upstream-test.96YfAz/stdout.log) · [upstream-results.txt](../../runs/W50/P102/20261230T064059Z-upstream-test.96YfAz/upstream-results.txt) · [upstream-test-blobs.txt](../../runs/W50/P102/20261230T064059Z-upstream-test.96YfAz/upstream-test-blobs.txt) |
| 课程自动化 | 通过 | [exit-code.txt](../../runs/W50/P102/20261230T063205Z-contract.qhF6gf/exit-code.txt) · [argv.sh](../../runs/W50/P102/20261230T063205Z-contract.qhF6gf/argv.sh) · [stdout.log](../../runs/W50/P102/20261230T063205Z-contract.qhF6gf/stdout.log) · [metrics.json](../../runs/W50/P102/20261230T063205Z-contract.qhF6gf/metrics.json) · [odometry.csv](../../runs/W50/P102/20261230T063205Z-contract.qhF6gf/odometry.csv) |
| 静态源码检查 | 通过 | [上游入口与解析结果](SOURCE_INDEX.md) |

[README.md](README.md) · [SOURCE_MAP.md](SOURCE_MAP.md) · [ENV.md](ENV.md) · [EXPERIMENT.md](EXPERIMENT.md) · [LICENSE_REVIEW.md](LICENSE_REVIEW.md) · [source_scope.txt](source_scope.txt)

R2025a/Xvfb 软件渲染通过。官方位置传感器样例将同版物理 PROTO 映射为本地资源后采集到 396 帧，运动学差速车通过 190 帧里程计和固定噪声核验，6 个离线用例通过。 1 项上游 Supervisor API 回归报告通过，缩放字段写入有空值诊断。
