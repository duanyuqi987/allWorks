# P133 NASA ROSA ROS 只读查询

W61 · D02。ROSA 将模型工具调用交给 LangChain 执行器，ROS 2 工具可使用共享 rclpy 节点或系统 `ros2` 命令。课程在隔离 ROS 图里读取合成温度节点、话题与一帧数据，通过固定工具表限制代理可用能力。

固定源码为 `ec777da5905aa1d6f78dda92cdc0b8172a328445`，项目版本 1.0.11。合成温度源使用 `sensor_msgs/msg/Temperature`，仿真帧为 `p133_sim`。

[验收状态](status.md) · [源码路径](SOURCE_MAP.md) · [环境](ENV.md) · [实验](EXPERIMENT.md) · [许可](LICENSE_REVIEW.md) · [复跑入口](../../labs/P133/README.md)
