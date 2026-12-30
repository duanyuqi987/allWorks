# P133 源码路径

固定提交 `ec777da5905aa1d6f78dda92cdc0b8172a328445`。

| 路径 | 观察点 |
| --- | --- |
| [ROSA 初始化与 `invoke`](https://github.com/nasa-jpl/rosa/blob/ec777da5905aa1d6f78dda92cdc0b8172a328445/src/rosa/rosa.py#L87-L170) | 构造工具表、提示和执行器，调用同步代理并记录对话。 |
| [工具调用执行器](https://github.com/nasa-jpl/rosa/blob/ec777da5905aa1d6f78dda92cdc0b8172a328445/src/rosa/rosa.py#L256-L289) | `AgentExecutor` 使用构造时选定的工具，模型需具备 LangChain 工具调用接口。 |
| [工具清单和结果过滤](https://github.com/nasa-jpl/rosa/blob/ec777da5905aa1d6f78dda92cdc0b8172a328445/src/rosa/tools/__init__.py#L22-L113) | `ROSATools` 收集工具，`inject_blacklist` 将条目过滤条件注入支持的参数。课程按工具名限制可调用能力。 |
| [共享 ROS 2 节点](https://github.com/nasa-jpl/rosa/blob/ec777da5905aa1d6f78dda92cdc0b8172a328445/src/rosa/tools/ros2.py#L26-L101) | 有匹配的 rclpy 时走共享节点，无法构建时查询可回退 CLI。 |
| [节点与话题查询](https://github.com/nasa-jpl/rosa/blob/ec777da5905aa1d6f78dda92cdc0b8172a328445/src/rosa/tools/ros2.py#L216-L262) | 枚举图后应用表达式和条目过滤条件。 |
| [单帧读取](https://github.com/nasa-jpl/rosa/blob/ec777da5905aa1d6f78dda92cdc0b8172a328445/src/rosa/tools/ros2.py#L264-L311) | `ros2_topic_echo` 限制帧数，通过参数数组启动系统 `ros2 topic echo --once`。 |
| [示例模型配置](https://github.com/nasa-jpl/rosa/blob/ec777da5905aa1d6f78dda92cdc0b8172a328445/src/turtle_agent/scripts/llm.py#L21-L68) | 演示模型配置支持 OpenAI、Anthropic 和 Ollama，外部服务需要相应授权或本机已有模型。 |

课程使用固定的三种只读工具，调用上游节点列表、话题列表及接口详情、消息读取函数。代理异常选例由本地脚本模型生成，保留实际 `AgentExecutor` 对未知工具的反馈。 [课程运行入口](../../labs/P133/check_rosa.py)
