# P099 Genesis-Embodied-AI/genesis-world 验收

W49，原记录 A04，仓库数字 ID 712225112。
固定 Git 提交 c5c7499ed91fb41123d6414afdc6cc32433cb3a4。稀疏检出。本地 160 个文件，固定 Git 树 566 个路径。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码检出 | 通过 | [上游身份](https://api.github.com/repos/Genesis-Embodied-AI/genesis-world) |
| 环境 | 通过 | [exit-code.txt](../../runs/W49/P099/20261230T071506Z-env.a7uzdw/exit-code.txt) · [argv.sh](../../runs/W49/P099/20261230T071506Z-env.a7uzdw/argv.sh) · [stdout.log](../../runs/W49/P099/20261230T071506Z-env.a7uzdw/stdout.log) · [package-versions.json](../../runs/W49/P099/20261230T071506Z-env.a7uzdw/package-versions.json) |
| 源码分析 | 通过 | [SOURCE_MAP.md](../../analysis/P099/SOURCE_MAP.md) |
| 离线实验 | 通过 | [exit-code.txt](../../runs/W49/P099/20261230T065731Z-offline.cn1Z6C/exit-code.txt) · [argv.sh](../../runs/W49/P099/20261230T065731Z-offline.cn1Z6C/argv.sh) · [stderr.log](../../runs/W49/P099/20261230T065731Z-offline.cn1Z6C/stderr.log) · [exit-code.txt](../../runs/W49/P099/20261230T065731Z-offline.JSLdqe/exit-code.txt) · [argv.sh](../../runs/W49/P099/20261230T065731Z-offline.JSLdqe/argv.sh) · [stdout.log](../../runs/W49/P099/20261230T065731Z-offline.JSLdqe/stdout.log) |
| 官方案例 | 通过 | [exit-code.txt](../../runs/W49/P099/20261230T071051Z-official.ejIoMA/exit-code.txt) · [argv.sh](../../runs/W49/P099/20261230T071051Z-official.ejIoMA/argv.sh) · [stdout.log](../../runs/W49/P099/20261230T071051Z-official.ejIoMA/stdout.log) · [test-source.txt](../../runs/W49/P099/20261230T071051Z-official.ejIoMA/test-source.txt) |
| 上游测试 | 通过 | [exit-code.txt](../../runs/W49/P099/20261230T071324Z-upstream-test.gIz7fp/exit-code.txt) · [argv.sh](../../runs/W49/P099/20261230T071324Z-upstream-test.gIz7fp/argv.sh) · [stdout.log](../../runs/W49/P099/20261230T071324Z-upstream-test.gIz7fp/stdout.log) · [test-source.txt](../../runs/W49/P099/20261230T071324Z-upstream-test.gIz7fp/test-source.txt) |
| 课程自动化 | 通过 | [exit-code.txt](../../runs/W49/P099/20261230T071217Z-contract.j8xMpa/exit-code.txt) · [argv.sh](../../runs/W49/P099/20261230T071217Z-contract.j8xMpa/argv.sh) · [result.json](../../runs/W49/P099/20261230T071217Z-contract.j8xMpa/result.json) · [trajectory.json](../../runs/W49/P099/20261230T071217Z-contract.j8xMpa/trajectory.json) |
| 静态源码检查 | 通过 | [上游入口与解析结果](SOURCE_INDEX.md) |

[README.md](README.md) · [SOURCE_MAP.md](SOURCE_MAP.md) · [ENV.md](ENV.md) · [EXPERIMENT.md](EXPERIMENT.md) · [LICENSE_REVIEW.md](LICENSE_REVIEW.md) · [source_scope.txt](source_scope.txt)

固定 Genesis 1.7.0 原版双箱接触在 CPU 上比较两种接触算法，各 8 步，观察到 2–5 及 1–8 个接触点。课程真实落体推进 160 步，首次接触 0.310 s，结束球心高度 0.049892 m。上游两种 CPU 数组模式通过，独立离线六项通过。

- 本次官方运行覆盖双箱接触。Franka 入门脚本的独立资产、GPU 与图像渲染仍缺验证。
