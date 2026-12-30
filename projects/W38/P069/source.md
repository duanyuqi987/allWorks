# P069 CrewAI 源码导读

固定提交 `7122963e4f05905a6c9581f8669830f362b4c5a6`。本例沿用 Flow 装饰器和 SQLite 持久化。

| 文件 | 调用链 |
| --- | --- |
| [公开 Flow 类](../../../upstream/W38/P069/lib/crewai/src/crewai/flow/flow.py#L37) | 在运行时 Flow 上提供实例状态和对话接口，流程由启动与监听事件驱动。 |
| [持久化接口](../../../upstream/W38/P069/lib/crewai/src/crewai/flow/persistence) | 提供 `persist` 装饰器，通过 SQLite 实现按状态 ID 存储与恢复。 |
| [上游状态测试](../../../upstream/W38/P069/lib/crewai/tests/test_flow_persistence.py) | 验证结构化状态、方法与类持久化、状态 ID 恢复。 |
| [Flow 官方示例](../../../upstream/W38/P069/docs/v1.15.45/en/concepts/flows.mdx) | 说明通过 `@start`、`@listen`、`@persist` 构造可复跑的流程。 |
