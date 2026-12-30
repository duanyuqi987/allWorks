# P135 AI4ROS/llama_ros 上游源码入口

固定提交 `a829aee88cd67bb7e8837565c7e092b2c85b4815`，本次读取了 160 个实际检出文件。
Python 解析通过 56 个，失败 0 个。使用 Python 3.12.13。
本节是静态检查。执行官方案例、构建扩展和运行上游测试均以对应阶段的实测为准。

## 构建与环境清单

- [llama_bringup/CMakeLists.txt](https://github.com/AI4ROS/llama_ros/blob/a829aee88cd67bb7e8837565c7e092b2c85b4815/llama_bringup/CMakeLists.txt)
- [llama_bringup/package.xml](https://github.com/AI4ROS/llama_ros/blob/a829aee88cd67bb7e8837565c7e092b2c85b4815/llama_bringup/package.xml)
- [llama_bt/CMakeLists.txt](https://github.com/AI4ROS/llama_ros/blob/a829aee88cd67bb7e8837565c7e092b2c85b4815/llama_bt/CMakeLists.txt)
- [llama_bt/package.xml](https://github.com/AI4ROS/llama_ros/blob/a829aee88cd67bb7e8837565c7e092b2c85b4815/llama_bt/package.xml)
- [llama_bt/test/CMakeLists.txt](https://github.com/AI4ROS/llama_ros/blob/a829aee88cd67bb7e8837565c7e092b2c85b4815/llama_bt/test/CMakeLists.txt)
- [llama_bt/test/action/CMakeLists.txt](https://github.com/AI4ROS/llama_ros/blob/a829aee88cd67bb7e8837565c7e092b2c85b4815/llama_bt/test/action/CMakeLists.txt)
- [llama_cli/package.xml](https://github.com/AI4ROS/llama_ros/blob/a829aee88cd67bb7e8837565c7e092b2c85b4815/llama_cli/package.xml)
- [llama_cli/setup.py](https://github.com/AI4ROS/llama_ros/blob/a829aee88cd67bb7e8837565c7e092b2c85b4815/llama_cli/setup.py)
- [llama_cpp_vendor/CMakeLists.txt](https://github.com/AI4ROS/llama_ros/blob/a829aee88cd67bb7e8837565c7e092b2c85b4815/llama_cpp_vendor/CMakeLists.txt)
- [llama_cpp_vendor/package.xml](https://github.com/AI4ROS/llama_ros/blob/a829aee88cd67bb7e8837565c7e092b2c85b4815/llama_cpp_vendor/package.xml)
- [llama_demos/CMakeLists.txt](https://github.com/AI4ROS/llama_ros/blob/a829aee88cd67bb7e8837565c7e092b2c85b4815/llama_demos/CMakeLists.txt)
- [llama_demos/package.xml](https://github.com/AI4ROS/llama_ros/blob/a829aee88cd67bb7e8837565c7e092b2c85b4815/llama_demos/package.xml)
- [llama_msgs/CMakeLists.txt](https://github.com/AI4ROS/llama_ros/blob/a829aee88cd67bb7e8837565c7e092b2c85b4815/llama_msgs/CMakeLists.txt)
- [llama_msgs/package.xml](https://github.com/AI4ROS/llama_ros/blob/a829aee88cd67bb7e8837565c7e092b2c85b4815/llama_msgs/package.xml)

## 上游样例候选

当前检出范围内未发现。

## 上游测试候选

- [llama_bt/test/action/test_generate_chat_action.cpp](https://github.com/AI4ROS/llama_ros/blob/a829aee88cd67bb7e8837565c7e092b2c85b4815/llama_bt/test/action/test_generate_chat_action.cpp)
- [llama_bt/test/action/test_generate_response_action.cpp](https://github.com/AI4ROS/llama_ros/blob/a829aee88cd67bb7e8837565c7e092b2c85b4815/llama_bt/test/action/test_generate_response_action.cpp)
- [llama_bt/test/test_register.cpp](https://github.com/AI4ROS/llama_ros/blob/a829aee88cd67bb7e8837565c7e092b2c85b4815/llama_bt/test/test_register.cpp)
- [llama_cli/test/__init__.py](https://github.com/AI4ROS/llama_ros/blob/a829aee88cd67bb7e8837565c7e092b2c85b4815/llama_cli/test/__init__.py)
- [llama_cli/test/test_copyright.py](https://github.com/AI4ROS/llama_ros/blob/a829aee88cd67bb7e8837565c7e092b2c85b4815/llama_cli/test/test_copyright.py)
- [llama_cli/test/test_flake8.py](https://github.com/AI4ROS/llama_ros/blob/a829aee88cd67bb7e8837565c7e092b2c85b4815/llama_cli/test/test_flake8.py)
- [llama_cli/test/test_pep257.py](https://github.com/AI4ROS/llama_ros/blob/a829aee88cd67bb7e8837565c7e092b2c85b4815/llama_cli/test/test_pep257.py)
- [llama_cli/test/test_prompt_cancellation.py](https://github.com/AI4ROS/llama_ros/blob/a829aee88cd67bb7e8837565c7e092b2c85b4815/llama_cli/test/test_prompt_cancellation.py)
- [llama_ros/test/test_chat_session_slot.cpp](https://github.com/AI4ROS/llama_ros/blob/a829aee88cd67bb7e8837565c7e092b2c85b4815/llama_ros/test/test_chat_session_slot.cpp)
- [llama_ros/test/test_decision_model.cpp](https://github.com/AI4ROS/llama_ros/blob/a829aee88cd67bb7e8837565c7e092b2c85b4815/llama_ros/test/test_decision_model.cpp)
- [llama_ros/test/test_kv_cache_reuse.cpp](https://github.com/AI4ROS/llama_ros/blob/a829aee88cd67bb7e8837565c7e092b2c85b4815/llama_ros/test/test_kv_cache_reuse.cpp)
- [llama_ros/test/test_llama_decision.cpp](https://github.com/AI4ROS/llama_ros/blob/a829aee88cd67bb7e8837565c7e092b2c85b4815/llama_ros/test/test_llama_decision.cpp)

## 主要 Python 文件与入口符号

- [llama_bringup/launch/Qwen3.5-MTP.launch.py](https://github.com/AI4ROS/llama_ros/blob/a829aee88cd67bb7e8837565c7e092b2c85b4815/llama_bringup/launch/Qwen3.5-MTP.launch.py) · `generate_launch_description`
- [llama_bringup/launch/base.launch.py](https://github.com/AI4ROS/llama_ros/blob/a829aee88cd67bb7e8837565c7e092b2c85b4815/llama_bringup/launch/base.launch.py) · `generate_launch_description`
- [llama_bringup/launch/decision.launch.py](https://github.com/AI4ROS/llama_ros/blob/a829aee88cd67bb7e8837565c7e092b2c85b4815/llama_bringup/launch/decision.launch.py) · `generate_launch_description`
- [llama_bringup/launch/image-decision.launch.py](https://github.com/AI4ROS/llama_ros/blob/a829aee88cd67bb7e8837565c7e092b2c85b4815/llama_bringup/launch/image-decision.launch.py) · `generate_launch_description`
- [llama_bringup/launch/llama-3-speculative.launch.py](https://github.com/AI4ROS/llama_ros/blob/a829aee88cd67bb7e8837565c7e092b2c85b4815/llama_bringup/launch/llama-3-speculative.launch.py) · `generate_launch_description`
- [llama_bringup/launch/minicpm-2.6.launch.py](https://github.com/AI4ROS/llama_ros/blob/a829aee88cd67bb7e8837565c7e092b2c85b4815/llama_bringup/launch/minicpm-2.6.launch.py) · `generate_launch_description`
- [llama_bringup/launch/spaetzle.launch.py](https://github.com/AI4ROS/llama_ros/blob/a829aee88cd67bb7e8837565c7e092b2c85b4815/llama_bringup/launch/spaetzle.launch.py) · `generate_launch_description`
- [llama_demos/llama_demos/chatllama_agent_demo_node.py](https://github.com/AI4ROS/llama_ros/blob/a829aee88cd67bb7e8837565c7e092b2c85b4815/llama_demos/llama_demos/chatllama_agent_demo_node.py) · `get_inhabitants`、`get_curr_temperature`、`main`
- [llama_demos/llama_demos/chatllama_audio_demo_node.py](https://github.com/AI4ROS/llama_ros/blob/a829aee88cd67bb7e8837565c7e092b2c85b4815/llama_demos/llama_demos/chatllama_audio_demo_node.py) · `main`
- [llama_demos/llama_demos/chatllama_demo_node.py](https://github.com/AI4ROS/llama_ros/blob/a829aee88cd67bb7e8837565c7e092b2c85b4815/llama_demos/llama_demos/chatllama_demo_node.py) · `main`
- [llama_demos/llama_demos/chatllama_image_demo_node.py](https://github.com/AI4ROS/llama_ros/blob/a829aee88cd67bb7e8837565c7e092b2c85b4815/llama_demos/llama_demos/chatllama_image_demo_node.py) · `main`
- [llama_demos/llama_demos/chatllama_multi_audio_demo_node.py](https://github.com/AI4ROS/llama_ros/blob/a829aee88cd67bb7e8837565c7e092b2c85b4815/llama_demos/llama_demos/chatllama_multi_audio_demo_node.py) · `main`
