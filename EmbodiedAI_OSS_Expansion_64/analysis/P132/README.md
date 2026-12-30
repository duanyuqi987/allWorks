# P132 ROS MCP 只读诊断

W61 · D01。ROS MCP 将模型上下文协议的工具调用转换为 rosbridge 请求。课程用合成诊断节点观察 ROS 图、发布者、接口类型和单条状态，把开放式工具注册裁剪为可审计的只读子集。

固定源码为 `476591ac058f58cae810cc775e50b51f8d3d757c`，项目版本 3.1.2。实验由本地 Python 客户端发起。实验链路由 MCP stdio 客户端、rosbridge WebSocket、rosapi 和本地合成发布者构成。

[验收状态](status.md) · [源码路径](SOURCE_MAP.md) · [运行环境](ENV.md) · [实验](EXPERIMENT.md) · [许可](LICENSE_REVIEW.md) · [复跑命令](../../labs/P132/README.md)
