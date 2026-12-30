# P109 robocasa/robocasa 验收

W52，原记录 A14，仓库数字 ID 799171422。
固定 Git 提交 8471065f52d088a0070d310c0d6ed599d099089e。稀疏检出。本地 160 个文件，固定 Git 树 1243 个路径。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码检出 | 通过 | [上游身份](https://github.com/robocasa/robocasa) |
| 环境 | 通过 | [exit-code.txt](../../runs/W52/P109/20261230T064932Z-env.tyhnrI/exit-code.txt) · [argv.sh](../../runs/W52/P109/20261230T064932Z-env.tyhnrI/argv.sh) · [result.json](../../runs/W52/P109/20261230T064932Z-env.tyhnrI/result.json) · [mounts.txt](../../runs/W52/P109/20261230T064932Z-env.tyhnrI/mounts.txt) |
| 源码分析 | 通过 | [SOURCE_MAP.md](../../analysis/P109/SOURCE_MAP.md) |
| 离线实验 | 通过 | [exit-code.txt](../../runs/W52/P109/20261230T064932Z-offline.RyJKnc/exit-code.txt) · [argv.sh](../../runs/W52/P109/20261230T064932Z-offline.RyJKnc/argv.sh) · [stderr.log](../../runs/W52/P109/20261230T064932Z-offline.RyJKnc/stderr.log) |
| 官方案例 | 通过 | [exit-code.txt](../../runs/W52/P109/20261230T065247Z-official.TO04tP/exit-code.txt) · [argv.sh](../../runs/W52/P109/20261230T065247Z-official.TO04tP/argv.sh) · [result.json](../../runs/W52/P109/20261230T065247Z-official.TO04tP/result.json) · [trajectory.json](../../runs/W52/P109/20261230T065247Z-official.TO04tP/trajectory.json) |
| 上游测试 | 通过 | [exit-code.txt](../../runs/W52/P109/20261230T065300Z-upstream-test.HknaRV/exit-code.txt) · [argv.sh](../../runs/W52/P109/20261230T065300Z-upstream-test.HknaRV/argv.sh) · [stdout.log](../../runs/W52/P109/20261230T065300Z-upstream-test.HknaRV/stdout.log) · [test-source.txt](../../runs/W52/P109/20261230T065300Z-upstream-test.HknaRV/test-source.txt) · [exit-code.txt](../../runs/W52/P109/20261230T065201Z-upstream-test.brrapW/exit-code.txt) · [argv.sh](../../runs/W52/P109/20261230T065201Z-upstream-test.brrapW/argv.sh) · [stderr.log](../../runs/W52/P109/20261230T065201Z-upstream-test.brrapW/stderr.log) |
| 课程自动化 | 通过 | [exit-code.txt](../../runs/W52/P109/20261230T065257Z-contract.xPXGNS/exit-code.txt) · [argv.sh](../../runs/W52/P109/20261230T065257Z-contract.xPXGNS/argv.sh) · [result.json](../../runs/W52/P109/20261230T065257Z-contract.xPXGNS/result.json) · [trajectory.json](../../runs/W52/P109/20261230T065257Z-contract.xPXGNS/trajectory.json) |
| 静态源码检查 | 通过 | [上游入口与解析结果](SOURCE_INDEX.md) |

[README.md](README.md) · [SOURCE_MAP.md](SOURCE_MAP.md) · [ENV.md](ENV.md) · [EXPERIMENT.md](EXPERIMENT.md) · [LICENSE_REVIEW.md](LICENSE_REVIEW.md) · [source_scope.txt](source_scope.txt)

RoboCasa v0.2 的公开 OpenDrawer 在本机对应资产上运行 6 步，12 维动作，0.30 s。关闭默认初始化噪声后同种子短回合关节位置误差为零。原版测试加载单个白色水槽 MJCF，报告 0.0461 s。离线五项通过。

- 固定检出 RoboCasa365 1.0.1 已分析并解析。有效运行来自 v0.2、Robosuite v1.5.0 和 MuJoCo 3.2.6，新版依赖及对应资产的环境待验证。
- v0.2 原确定性测试仍因 Robosuite v1.5.0 移除 load_controller_config 在收集环节退出 1。上游测试通过证据限水槽加载选例。
- 六步零动作后抽屉未打开。示范数据、训练和策略检查点均未参与运行。
