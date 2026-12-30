# P132 合成诊断与只读策略

| 阶段 | 结果 | 证据 |
| --- | --- | --- |
| L0 | 6 个标准库用例通过，覆盖允许查询、发布和参数写入拒绝、无关读取拒绝、图字段和类型一致性。 | [离线用例](../../runs/W61/P132/20261230T072549Z-offline.7Y2Ic4/stderr.log) |
| 上游入口 | 固定源码的 `server.py --help` 退出 0，确认应用入口和依赖可载入。 | [入口输出](../../runs/W61/P132/20261230T072526Z-env.NW1gVr/stdout.log) |
| L1 MCP 与 ROS | 通过真实 stdio 握手调用六个只读工具。枚举 4 个节点和 1 个话题 `/p132/diagnostics`，类型为 `diagnostic_msgs/msg/DiagnosticArray`，发布者为 `/p132_diagnostics`。收到带合成标记和递增序号的诊断状态。 | [应用结果](../../runs/W61/P132/20261230T072527Z-official.ItwBle/mcp-result.json) [传输请求](../../runs/W61/P132/20261230T072527Z-official.ItwBle/requests.jsonl) |
| L1 权限负例 | 空话题、越界话题读取和未注册的发布工具请求均被拒绝。两次合成诊断样本序号为 11 和 12。传输日志只有查询、订阅和退订。 | [课程结果](../../runs/W61/P132/20261230T072549Z-contract.1uRf71/mcp-result.json) [传输审计](../../runs/W61/P132/20261230T072549Z-contract.1uRf71/requests.jsonl) |
| 上游单测 | 源树原单测 12 项通过。 | [上游单测](../../runs/W61/P132/20261230T072539Z-upstream-test.ytDI1o/stdout.log) |
| 上游集成选例 | 节点与话题测试文件原样执行，10 项通过。课程以私有命名空间中的实际 rosapi 与 WebSocket 替代 Docker 启动 fixture，工具仍调用上游函数。 | [选例结果](../../runs/W61/P132/20261230T072539Z-upstream-test.c8S4O3/stdout.log) [测试参数](../../runs/W61/P132/20261230T072539Z-upstream-test.c8S4O3/argv.sh) |

ROS 探针首轮取得节点和版本信息后，退出等待超时。直接运行同版官方入口文件并对清理设置时限后，启动、查询和退出都通过。 [首轮退出码](../../runs/W61/P132/20261230T072109Z-env.jBLNsg/exit-code.txt) [复测退出码](../../runs/W61/P132/20261230T072329Z-env.KWyMpu/exit-code.txt)

[复跑命令](../../labs/P132/README.md)
