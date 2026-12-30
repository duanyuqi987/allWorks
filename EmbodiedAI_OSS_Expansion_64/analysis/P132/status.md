# P132 robotmcp/ros-mcp-server 验收

W61，原记录 D01，仓库数字 ID 964371379。
固定 Git 提交 476591ac058f58cae810cc775e50b51f8d3d757c。稀疏检出。本地 140 个文件，固定 Git 树 208 个路径。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码检出 | 通过 | [上游身份](https://api.github.com/repos/robotmcp/ros-mcp-server) |
| 环境 | 通过 | [exit-code.txt](../../runs/W61/P132/20261230T072526Z-env.NW1gVr/exit-code.txt) · [argv.sh](../../runs/W61/P132/20261230T072526Z-env.NW1gVr/argv.sh) · [stdout.log](../../runs/W61/P132/20261230T072526Z-env.NW1gVr/stdout.log) · [isolation.txt](../../runs/W61/P132/20261230T072526Z-env.NW1gVr/isolation.txt) · [listeners.txt](../../runs/W61/P132/20261230T072526Z-env.NW1gVr/listeners.txt) · [exit-code.txt](../../runs/W61/P132/20261230T072605Z-env.PiYGNn/exit-code.txt) · [argv.sh](../../runs/W61/P132/20261230T072605Z-env.PiYGNn/argv.sh) · [stdout.log](../../runs/W61/P132/20261230T072605Z-env.PiYGNn/stdout.log) |
| 源码分析 | 通过 | [SOURCE_MAP.md](../../analysis/P132/SOURCE_MAP.md) |
| 离线实验 | 通过 | [exit-code.txt](../../runs/W61/P132/20261230T072549Z-offline.7Y2Ic4/exit-code.txt) · [argv.sh](../../runs/W61/P132/20261230T072549Z-offline.7Y2Ic4/argv.sh) · [stderr.log](../../runs/W61/P132/20261230T072549Z-offline.7Y2Ic4/stderr.log) |
| 官方案例 | 通过 | [exit-code.txt](../../runs/W61/P132/20261230T072527Z-official.ItwBle/exit-code.txt) · [argv.sh](../../runs/W61/P132/20261230T072527Z-official.ItwBle/argv.sh) · [mcp-result.json](../../runs/W61/P132/20261230T072527Z-official.ItwBle/mcp-result.json) · [requests.jsonl](../../runs/W61/P132/20261230T072527Z-official.ItwBle/requests.jsonl) · [ros-readiness.json](../../runs/W61/P132/20261230T072527Z-official.ItwBle/ros-readiness.json) |
| 上游测试 | 通过 | [exit-code.txt](../../runs/W61/P132/20261230T072539Z-upstream-test.ytDI1o/exit-code.txt) · [argv.sh](../../runs/W61/P132/20261230T072539Z-upstream-test.ytDI1o/argv.sh) · [stdout.log](../../runs/W61/P132/20261230T072539Z-upstream-test.ytDI1o/stdout.log) · [exit-code.txt](../../runs/W61/P132/20261230T072539Z-upstream-test.c8S4O3/exit-code.txt) · [argv.sh](../../runs/W61/P132/20261230T072539Z-upstream-test.c8S4O3/argv.sh) · [stdout.log](../../runs/W61/P132/20261230T072539Z-upstream-test.c8S4O3/stdout.log) |
| 课程自动化 | 通过 | [exit-code.txt](../../runs/W61/P132/20261230T072549Z-contract.1uRf71/exit-code.txt) · [argv.sh](../../runs/W61/P132/20261230T072549Z-contract.1uRf71/argv.sh) · [mcp-result.json](../../runs/W61/P132/20261230T072549Z-contract.1uRf71/mcp-result.json) · [requests.jsonl](../../runs/W61/P132/20261230T072549Z-contract.1uRf71/requests.jsonl) |
| 静态源码检查 | 通过 | [上游入口与解析结果](SOURCE_INDEX.md) |

[README.md](README.md) · [SOURCE_MAP.md](SOURCE_MAP.md) · [ENV.md](ENV.md) · [EXPERIMENT.md](EXPERIMENT.md) · [LICENSE_REVIEW.md](LICENSE_REVIEW.md) · [source_scope.txt](source_scope.txt)

固定 ROS MCP 3.1.2 通过 Humble 2.0.8 rosbridge 的隔离 stdio 验证，读取 4 个节点、1 个合成诊断话题和递增序号。拒绝 3 项越界调用。原单测 12 项通过，原集成测试逻辑在替代 Docker 的隔离启动 fixture 上通过 10 项。课程离线六项通过。

- 验收使用合成诊断与本地 stdio。Docker 全量套件、HTTP 传输和真实设备均未验证。
