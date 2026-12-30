# P132 源码路径

固定提交 `476591ac058f58cae810cc775e50b51f8d3d757c`。

| 路径 | 观察点 |
| --- | --- |
| [服务入口和默认注册](https://github.com/robotmcp/ros-mcp-server/blob/476591ac058f58cae810cc775e50b51f8d3d757c/ros_mcp/main.py#L13-L34) | 入口初始化 FastMCP 实例和 WebSocket 管理器，上游默认注册多个工具组。 |
| [节点枚举和详情](https://github.com/robotmcp/ros-mcp-server/blob/476591ac058f58cae810cc775e50b51f8d3d757c/ros_mcp/tools/nodes.py#L17-L122) | `get_nodes` 和 `get_node_details` 通过 rosapi 查询节点、发布、订阅和服务信息。 |
| [话题注册与类型查询](https://github.com/robotmcp/ros-mcp-server/blob/476591ac058f58cae810cc775e50b51f8d3d757c/ros_mcp/tools/topics.py#L24-L112) | `get_topics` 返回平行的话题和类型列表，`get_topic_type` 查询单项接口。 |
| [单条消息读取](https://github.com/robotmcp/ros-mcp-server/blob/476591ac058f58cae810cc775e50b51f8d3d757c/ros_mcp/tools/topics.py#L268-L409) | `subscribe_once` 发送订阅、在时限内等待匹配帧并解除订阅。 |
| [版本与服务路径识别](https://github.com/robotmcp/ros-mcp-server/blob/476591ac058f58cae810cc775e50b51f8d3d757c/ros_mcp/utils/rosapi_types.py#L55-L152) | 查询 `get_ros_version`，并根据响应选择 rosapi 服务前缀与类型格式。 |
| [请求发送和响应解析](https://github.com/robotmcp/ros-mcp-server/blob/476591ac058f58cae810cc775e50b51f8d3d757c/ros_mcp/utils/websocket.py#L382-L411) | 对 rosbridge JSON 请求进行发送、超时等待和解码。 |

课程服务只启用节点和话题工具组，并按明确白名单选取六项。传输层再次核对 rosapi 读取方法和合成话题。MCP `readOnlyHint` 告知调用端工具用途，运行时白名单和桥的发布限制承担实际约束。 [课程服务](../../labs/P132/readonly_server.py) [离线策略](../../labs/P132/demo.py)
