# P133 nasa-jpl/rosa 上游源码入口

固定提交 `ec777da5905aa1d6f78dda92cdc0b8172a328445`，本次读取了 46 个实际检出文件。
Python 解析通过 29 个，失败 0 个。使用 Python 3.12.13。
本节是静态检查。执行官方案例、构建扩展和运行上游测试均以对应阶段的实测为准。

## 构建与环境清单

- [pyproject.toml](https://github.com/nasa-jpl/rosa/blob/ec777da5905aa1d6f78dda92cdc0b8172a328445/pyproject.toml)
- [setup.py](https://github.com/nasa-jpl/rosa/blob/ec777da5905aa1d6f78dda92cdc0b8172a328445/setup.py)
- [src/turtle_agent/CMakeLists.txt](https://github.com/nasa-jpl/rosa/blob/ec777da5905aa1d6f78dda92cdc0b8172a328445/src/turtle_agent/CMakeLists.txt)
- [src/turtle_agent/package.xml](https://github.com/nasa-jpl/rosa/blob/ec777da5905aa1d6f78dda92cdc0b8172a328445/src/turtle_agent/package.xml)

## 上游样例候选

当前检出范围内未发现。

## 上游测试候选

- [tests/__init__.py](https://github.com/nasa-jpl/rosa/blob/ec777da5905aa1d6f78dda92cdc0b8172a328445/tests/__init__.py)
- [tests/test_rosa/__init__.py](https://github.com/nasa-jpl/rosa/blob/ec777da5905aa1d6f78dda92cdc0b8172a328445/tests/test_rosa/__init__.py)
- [tests/test_rosa/test_prompts.py](https://github.com/nasa-jpl/rosa/blob/ec777da5905aa1d6f78dda92cdc0b8172a328445/tests/test_rosa/test_prompts.py)
- [tests/test_rosa/test_rosa.py](https://github.com/nasa-jpl/rosa/blob/ec777da5905aa1d6f78dda92cdc0b8172a328445/tests/test_rosa/test_rosa.py)
- [tests/test_rosa/test_signal_handling.py](https://github.com/nasa-jpl/rosa/blob/ec777da5905aa1d6f78dda92cdc0b8172a328445/tests/test_rosa/test_signal_handling.py)
- [tests/test_rosa/tools/__init__.py](https://github.com/nasa-jpl/rosa/blob/ec777da5905aa1d6f78dda92cdc0b8172a328445/tests/test_rosa/tools/__init__.py)
- [tests/test_rosa/tools/test_calculation.py](https://github.com/nasa-jpl/rosa/blob/ec777da5905aa1d6f78dda92cdc0b8172a328445/tests/test_rosa/tools/test_calculation.py)
- [tests/test_rosa/tools/test_log.py](https://github.com/nasa-jpl/rosa/blob/ec777da5905aa1d6f78dda92cdc0b8172a328445/tests/test_rosa/tools/test_log.py)
- [tests/test_rosa/tools/test_ros1.py](https://github.com/nasa-jpl/rosa/blob/ec777da5905aa1d6f78dda92cdc0b8172a328445/tests/test_rosa/tools/test_ros1.py)
- [tests/test_rosa/tools/test_ros2.py](https://github.com/nasa-jpl/rosa/blob/ec777da5905aa1d6f78dda92cdc0b8172a328445/tests/test_rosa/tools/test_ros2.py)
- [tests/test_rosa/tools/test_rosa_tools.py](https://github.com/nasa-jpl/rosa/blob/ec777da5905aa1d6f78dda92cdc0b8172a328445/tests/test_rosa/tools/test_rosa_tools.py)
- [tests/test_rosa/tools/test_system.py](https://github.com/nasa-jpl/rosa/blob/ec777da5905aa1d6f78dda92cdc0b8172a328445/tests/test_rosa/tools/test_system.py)

## 主要 Python 文件与入口符号

- [src/rosa/prompts.py](https://github.com/nasa-jpl/rosa/blob/ec777da5905aa1d6f78dda92cdc0b8172a328445/src/rosa/prompts.py) · `RobotSystemPrompts`
- [src/rosa/rosa.py](https://github.com/nasa-jpl/rosa/blob/ec777da5905aa1d6f78dda92cdc0b8172a328445/src/rosa/rosa.py) · `ROSA`
- [src/rosa/tools/__init__.py](https://github.com/nasa-jpl/rosa/blob/ec777da5905aa1d6f78dda92cdc0b8172a328445/src/rosa/tools/__init__.py) · `inject_blacklist`、`ROSATools`
- [src/rosa/tools/calculation.py](https://github.com/nasa-jpl/rosa/blob/ec777da5905aa1d6f78dda92cdc0b8172a328445/src/rosa/tools/calculation.py) · `add_all`、`multiply_all`、`mean`、`median`、`mode`、`variance`
- [src/rosa/tools/log.py](https://github.com/nasa-jpl/rosa/blob/ec777da5905aa1d6f78dda92cdc0b8172a328445/src/rosa/tools/log.py) · `get_allowed_log_directories`、`is_path_within_directories`、`read_log`
- [src/rosa/tools/ros1.py](https://github.com/nasa-jpl/rosa/blob/ec777da5905aa1d6f78dda92cdc0b8172a328445/src/rosa/tools/ros1.py) · `get_entities`、`rosgraph_get`、`rostopic_list`、`rosnode_list`、`rostopic_info`、`rostopic_echo`
- [src/rosa/tools/ros2.py](https://github.com/nasa-jpl/rosa/blob/ec777da5905aa1d6f78dda92cdc0b8172a328445/src/rosa/tools/ros2.py) · `ROSANode`、`is_hidden_name`、`filter_entities`、`split_node_name`、`execute_ros_command`、`validate_ros_name`
- [src/rosa/tools/system.py](https://github.com/nasa-jpl/rosa/blob/ec777da5905aa1d6f78dda92cdc0b8172a328445/src/rosa/tools/system.py) · `set_verbosity`、`set_debugging`、`wait`
- [src/turtle_agent/scripts/help.py](https://github.com/nasa-jpl/rosa/blob/ec777da5905aa1d6f78dda92cdc0b8172a328445/src/turtle_agent/scripts/help.py) · `get_help`
- [src/turtle_agent/scripts/llm.py](https://github.com/nasa-jpl/rosa/blob/ec777da5905aa1d6f78dda92cdc0b8172a328445/src/turtle_agent/scripts/llm.py) · `get_llm`、`get_env_variable`
- [src/turtle_agent/scripts/prompts.py](https://github.com/nasa-jpl/rosa/blob/ec777da5905aa1d6f78dda92cdc0b8172a328445/src/turtle_agent/scripts/prompts.py) · `get_prompts`
- [src/turtle_agent/scripts/turtle_agent.py](https://github.com/nasa-jpl/rosa/blob/ec777da5905aa1d6f78dda92cdc0b8172a328445/src/turtle_agent/scripts/turtle_agent.py) · `GracefulInterruptHandler`、`cool_turtle_tool`、`TurtleAgent`、`main`
