# P134 RobotecAI/rai 上游源码入口

固定提交 `6c226e878aac06a12c3a2a23935e9b6ccdf97681`，本次读取了 160 个实际检出文件。
Python 解析通过 91 个，失败 0 个。使用 Python 3.12.13。
本节是静态检查。执行官方案例、构建扩展和运行上游测试均以对应阶段的实测为准。

## 构建与环境清单

- [pyproject.toml](https://github.com/RobotecAI/rai/blob/6c226e878aac06a12c3a2a23935e9b6ccdf97681/pyproject.toml)
- [src/rai_bench/pyproject.toml](https://github.com/RobotecAI/rai/blob/6c226e878aac06a12c3a2a23935e9b6ccdf97681/src/rai_bench/pyproject.toml)
- [src/rai_bringup/package.xml](https://github.com/RobotecAI/rai/blob/6c226e878aac06a12c3a2a23935e9b6ccdf97681/src/rai_bringup/package.xml)
- [src/rai_core/pyproject.toml](https://github.com/RobotecAI/rai/blob/6c226e878aac06a12c3a2a23935e9b6ccdf97681/src/rai_core/pyproject.toml)
- [src/rai_extensions/rai_perception/pyproject.toml](https://github.com/RobotecAI/rai/blob/6c226e878aac06a12c3a2a23935e9b6ccdf97681/src/rai_extensions/rai_perception/pyproject.toml)
- [src/rai_finetune/pyproject.toml](https://github.com/RobotecAI/rai/blob/6c226e878aac06a12c3a2a23935e9b6ccdf97681/src/rai_finetune/pyproject.toml)
- [src/rai_s2s/pyproject.toml](https://github.com/RobotecAI/rai/blob/6c226e878aac06a12c3a2a23935e9b6ccdf97681/src/rai_s2s/pyproject.toml)
- [src/rai_semap/pyproject.toml](https://github.com/RobotecAI/rai/blob/6c226e878aac06a12c3a2a23935e9b6ccdf97681/src/rai_semap/pyproject.toml)
- [src/rai_sim/pyproject.toml](https://github.com/RobotecAI/rai/blob/6c226e878aac06a12c3a2a23935e9b6ccdf97681/src/rai_sim/pyproject.toml)
- [src/rai_whoami/pyproject.toml](https://github.com/RobotecAI/rai/blob/6c226e878aac06a12c3a2a23935e9b6ccdf97681/src/rai_whoami/pyproject.toml)

## 上游样例候选

- [examples/__init__.py](https://github.com/RobotecAI/rai/blob/6c226e878aac06a12c3a2a23935e9b6ccdf97681/examples/__init__.py)
- [examples/agents/react.py](https://github.com/RobotecAI/rai/blob/6c226e878aac06a12c3a2a23935e9b6ccdf97681/examples/agents/react.py)
- [examples/agents/react_ros2.py](https://github.com/RobotecAI/rai/blob/6c226e878aac06a12c3a2a23935e9b6ccdf97681/examples/agents/react_ros2.py)
- [examples/agents/state_based.py](https://github.com/RobotecAI/rai/blob/6c226e878aac06a12c3a2a23935e9b6ccdf97681/examples/agents/state_based.py)
- [examples/agents/streamlit_react.py](https://github.com/RobotecAI/rai/blob/6c226e878aac06a12c3a2a23935e9b6ccdf97681/examples/agents/streamlit_react.py)
- [examples/agriculture-demo.py](https://github.com/RobotecAI/rai/blob/6c226e878aac06a12c3a2a23935e9b6ccdf97681/examples/agriculture-demo.py)
- [examples/debugging_assistant.py](https://github.com/RobotecAI/rai/blob/6c226e878aac06a12c3a2a23935e9b6ccdf97681/examples/debugging_assistant.py)
- [examples/manipulation-demo-no-binary.launch.py](https://github.com/RobotecAI/rai/blob/6c226e878aac06a12c3a2a23935e9b6ccdf97681/examples/manipulation-demo-no-binary.launch.py)
- [examples/manipulation-demo-streamlit.py](https://github.com/RobotecAI/rai/blob/6c226e878aac06a12c3a2a23935e9b6ccdf97681/examples/manipulation-demo-streamlit.py)
- [examples/manipulation-demo-v1.py](https://github.com/RobotecAI/rai/blob/6c226e878aac06a12c3a2a23935e9b6ccdf97681/examples/manipulation-demo-v1.py)
- [examples/manipulation-demo.launch.py](https://github.com/RobotecAI/rai/blob/6c226e878aac06a12c3a2a23935e9b6ccdf97681/examples/manipulation-demo.launch.py)
- [examples/manipulation-demo.py](https://github.com/RobotecAI/rai/blob/6c226e878aac06a12c3a2a23935e9b6ccdf97681/examples/manipulation-demo.py)

## 上游测试候选

- [tests/__init__.py](https://github.com/RobotecAI/rai/blob/6c226e878aac06a12c3a2a23935e9b6ccdf97681/tests/__init__.py)
- [tests/agents/langchain/test_hri_callback_handler.py](https://github.com/RobotecAI/rai/blob/6c226e878aac06a12c3a2a23935e9b6ccdf97681/tests/agents/langchain/test_hri_callback_handler.py)
- [tests/agents/langchain/test_langchain_agent.py](https://github.com/RobotecAI/rai/blob/6c226e878aac06a12c3a2a23935e9b6ccdf97681/tests/agents/langchain/test_langchain_agent.py)
- [tests/agents/langchain/test_langchain_agent_max_size.py](https://github.com/RobotecAI/rai/blob/6c226e878aac06a12c3a2a23935e9b6ccdf97681/tests/agents/langchain/test_langchain_agent_max_size.py)
- [tests/agents/langchain/test_megamind.py](https://github.com/RobotecAI/rai/blob/6c226e878aac06a12c3a2a23935e9b6ccdf97681/tests/agents/langchain/test_megamind.py)
- [tests/agents/langchain/test_state_based_config.py](https://github.com/RobotecAI/rai/blob/6c226e878aac06a12c3a2a23935e9b6ccdf97681/tests/agents/langchain/test_state_based_config.py)
- [tests/agents/langchain/test_tool_runner.py](https://github.com/RobotecAI/rai/blob/6c226e878aac06a12c3a2a23935e9b6ccdf97681/tests/agents/langchain/test_tool_runner.py)
- [tests/agents/test_agent_runner.py](https://github.com/RobotecAI/rai/blob/6c226e878aac06a12c3a2a23935e9b6ccdf97681/tests/agents/test_agent_runner.py)
- [tests/agents/test_streamlit_integration.py](https://github.com/RobotecAI/rai/blob/6c226e878aac06a12c3a2a23935e9b6ccdf97681/tests/agents/test_streamlit_integration.py)
- [tests/aggregators/test_base_aggregator.py](https://github.com/RobotecAI/rai/blob/6c226e878aac06a12c3a2a23935e9b6ccdf97681/tests/aggregators/test_base_aggregator.py)
- [tests/aggregators/test_ros2_logs_aggregator.py](https://github.com/RobotecAI/rai/blob/6c226e878aac06a12c3a2a23935e9b6ccdf97681/tests/aggregators/test_ros2_logs_aggregator.py)
- [tests/communication/__init__.py](https://github.com/RobotecAI/rai/blob/6c226e878aac06a12c3a2a23935e9b6ccdf97681/tests/communication/__init__.py)
