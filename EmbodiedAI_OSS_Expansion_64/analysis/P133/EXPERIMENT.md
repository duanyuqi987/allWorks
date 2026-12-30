# P133 虚拟温度状态读取

| 阶段 | 结果 | 证据 |
| --- | --- | --- |
| L0 | 7 个标准库用例通过，验证读取工具范围、消息帧标记、有限温度和非负方差。 | [课程离线用例](../../runs/W61/P133/20261230T072908Z-offline.uTIdo6/stderr.log) |
| ROS 2 采样 | 系统 Humble 的 `ros2 topic echo` 回读合成温度 21.75 °C、方差 0.04、帧 `p133_sim`。 | [原始虚拟样本](../../runs/W61/P133/20261230T072908Z-env.XkiGIM/ros-sample.yaml) |
| L1 上游读取工具 | ROSA 1.0.11 固定源码经 Humble CLI 查询到 `/p133_temperature_sensor`、唯一合成话题 `/p133/temperature` 和 1 个发布者。实际回读 `sensor_msgs/msg/Temperature` 接口与合成样本。 | [直接工具结果](../../runs/W61/P133/20261230T073407Z-official.2vfqFj/rosa-result.json) |
| L1 代理闭环 | 本地脚本模型绑定三个只读工具，原 ROSA 执行器实际运行三项读取，结果与直接工具一致。额外请求的 `ros2_topic_pub` 因未注册而由执行器拒绝。 | [代理结果与拒绝反馈](../../runs/W61/P133/20261230T073407Z-contract.pUUcWA/rosa-result.json) |
| 上游测试选例 | 固定源码的计算、日志、工具注册和 ROS 2 Mock 用例共 95 项通过，1 项 ROS 1 用例跳过，2 项参数写入断言取消选择。另有一条上游 LangChain 旧接口弃用提示。 | [上游 pytest](../../runs/W61/P133/20261230T073407Z-upstream-test.WCIyDw/stdout.log) [测试参数](../../runs/W61/P133/20261230T073407Z-upstream-test.WCIyDw/argv.sh) |

Python 3.12 进程使用 ROSA 自带的 CLI 路径。Pytest 中对共享 rclpy 节点行为的断言用 Mock 驱动。模拟模型只生成固定的工具调用。实际传感器结果来自隔离 ROS 图。

[复跑入口](../../labs/P133/README.md)
