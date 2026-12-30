# P132 robotmcp/ros-mcp-server 上游源码入口

固定提交 `476591ac058f58cae810cc775e50b51f8d3d757c`，本次读取了 140 个实际检出文件。
Python 解析通过 66 个，失败 0 个。使用 Python 3.12.13。
本节是静态检查。执行官方案例、构建扩展和运行上游测试均以对应阶段的实测为准。

## 构建与环境清单

- [examples/4_unitree_go2/real_robot/go2_ws/src/go2_control/package.xml](https://github.com/robotmcp/ros-mcp-server/blob/476591ac058f58cae810cc775e50b51f8d3d757c/examples/4_unitree_go2/real_robot/go2_ws/src/go2_control/package.xml)
- [examples/4_unitree_go2/real_robot/go2_ws/src/go2_control/setup.py](https://github.com/robotmcp/ros-mcp-server/blob/476591ac058f58cae810cc775e50b51f8d3d757c/examples/4_unitree_go2/real_robot/go2_ws/src/go2_control/setup.py)
- [examples/4_unitree_go2/real_robot/go2_ws/src/go2_interfaces/CMakeLists.txt](https://github.com/robotmcp/ros-mcp-server/blob/476591ac058f58cae810cc775e50b51f8d3d757c/examples/4_unitree_go2/real_robot/go2_ws/src/go2_interfaces/CMakeLists.txt)
- [examples/4_unitree_go2/real_robot/go2_ws/src/go2_interfaces/package.xml](https://github.com/robotmcp/ros-mcp-server/blob/476591ac058f58cae810cc775e50b51f8d3d757c/examples/4_unitree_go2/real_robot/go2_ws/src/go2_interfaces/package.xml)
- [pyproject.toml](https://github.com/robotmcp/ros-mcp-server/blob/476591ac058f58cae810cc775e50b51f8d3d757c/pyproject.toml)

## 上游样例候选

- [examples/1_turtlesim/ros_mcp_turtlesim.launch.py](https://github.com/robotmcp/ros-mcp-server/blob/476591ac058f58cae810cc775e50b51f8d3d757c/examples/1_turtlesim/ros_mcp_turtlesim.launch.py)
- [examples/3_limo_mobile_robot/real_robot/scripts/cmd_vel_repeat.py](https://github.com/robotmcp/ros-mcp-server/blob/476591ac058f58cae810cc775e50b51f8d3d757c/examples/3_limo_mobile_robot/real_robot/scripts/cmd_vel_repeat.py)
- [examples/4_unitree_go2/isaac_sim/scripts/custom_rl_env.py](https://github.com/robotmcp/ros-mcp-server/blob/476591ac058f58cae810cc775e50b51f8d3d757c/examples/4_unitree_go2/isaac_sim/scripts/custom_rl_env.py)
- [examples/4_unitree_go2/isaac_sim/scripts/omniverse_sim.py](https://github.com/robotmcp/ros-mcp-server/blob/476591ac058f58cae810cc775e50b51f8d3d757c/examples/4_unitree_go2/isaac_sim/scripts/omniverse_sim.py)
- [examples/4_unitree_go2/real_robot/go2_ws/src/go2_control/go2_control/__init__.py](https://github.com/robotmcp/ros-mcp-server/blob/476591ac058f58cae810cc775e50b51f8d3d757c/examples/4_unitree_go2/real_robot/go2_ws/src/go2_control/go2_control/__init__.py)
- [examples/4_unitree_go2/real_robot/go2_ws/src/go2_control/go2_control/go2_backend.py](https://github.com/robotmcp/ros-mcp-server/blob/476591ac058f58cae810cc775e50b51f8d3d757c/examples/4_unitree_go2/real_robot/go2_ws/src/go2_control/go2_control/go2_backend.py)
- [examples/4_unitree_go2/real_robot/go2_ws/src/go2_control/go2_control/go2_service_node.py](https://github.com/robotmcp/ros-mcp-server/blob/476591ac058f58cae810cc775e50b51f8d3d757c/examples/4_unitree_go2/real_robot/go2_ws/src/go2_control/go2_control/go2_service_node.py)
- [examples/4_unitree_go2/real_robot/go2_ws/src/go2_control/setup.py](https://github.com/robotmcp/ros-mcp-server/blob/476591ac058f58cae810cc775e50b51f8d3d757c/examples/4_unitree_go2/real_robot/go2_ws/src/go2_control/setup.py)
- [examples/4_unitree_go2/real_robot/scripts/camera_bridge.py](https://github.com/robotmcp/ros-mcp-server/blob/476591ac058f58cae810cc775e50b51f8d3d757c/examples/4_unitree_go2/real_robot/scripts/camera_bridge.py)
- [examples/5_docker_turtlesim/launch_turtlesim.launch.py](https://github.com/robotmcp/ros-mcp-server/blob/476591ac058f58cae810cc775e50b51f8d3d757c/examples/5_docker_turtlesim/launch_turtlesim.launch.py)
- [examples/8_images/ros_mcp_images_demo.launch.py](https://github.com/robotmcp/ros-mcp-server/blob/476591ac058f58cae810cc775e50b51f8d3d757c/examples/8_images/ros_mcp_images_demo.launch.py)
- [examples/8_images/ros_mcp_images_demo_realsense.launch.py](https://github.com/robotmcp/ros-mcp-server/blob/476591ac058f58cae810cc775e50b51f8d3d757c/examples/8_images/ros_mcp_images_demo_realsense.launch.py)

## 上游测试候选

- [ros_mcp/prompts/test_actions_tools.py](https://github.com/robotmcp/ros-mcp-server/blob/476591ac058f58cae810cc775e50b51f8d3d757c/ros_mcp/prompts/test_actions_tools.py)
- [ros_mcp/prompts/test_connection_tools.py](https://github.com/robotmcp/ros-mcp-server/blob/476591ac058f58cae810cc775e50b51f8d3d757c/ros_mcp/prompts/test_connection_tools.py)
- [ros_mcp/prompts/test_nodes_tools.py](https://github.com/robotmcp/ros-mcp-server/blob/476591ac058f58cae810cc775e50b51f8d3d757c/ros_mcp/prompts/test_nodes_tools.py)
- [ros_mcp/prompts/test_parameters_tools.py](https://github.com/robotmcp/ros-mcp-server/blob/476591ac058f58cae810cc775e50b51f8d3d757c/ros_mcp/prompts/test_parameters_tools.py)
- [ros_mcp/prompts/test_server_tools.py](https://github.com/robotmcp/ros-mcp-server/blob/476591ac058f58cae810cc775e50b51f8d3d757c/ros_mcp/prompts/test_server_tools.py)
- [ros_mcp/prompts/test_services_tools.py](https://github.com/robotmcp/ros-mcp-server/blob/476591ac058f58cae810cc775e50b51f8d3d757c/ros_mcp/prompts/test_services_tools.py)
- [ros_mcp/prompts/test_topics_tools.py](https://github.com/robotmcp/ros-mcp-server/blob/476591ac058f58cae810cc775e50b51f8d3d757c/ros_mcp/prompts/test_topics_tools.py)
- [tests/installation/__init__.py](https://github.com/robotmcp/ros-mcp-server/blob/476591ac058f58cae810cc775e50b51f8d3d757c/tests/installation/__init__.py)
- [tests/installation/conftest.py](https://github.com/robotmcp/ros-mcp-server/blob/476591ac058f58cae810cc775e50b51f8d3d757c/tests/installation/conftest.py)
- [tests/installation/test_pip_install.py](https://github.com/robotmcp/ros-mcp-server/blob/476591ac058f58cae810cc775e50b51f8d3d757c/tests/installation/test_pip_install.py)
- [tests/installation/test_source_install.py](https://github.com/robotmcp/ros-mcp-server/blob/476591ac058f58cae810cc775e50b51f8d3d757c/tests/installation/test_source_install.py)
- [tests/installation/test_uvx_install.py](https://github.com/robotmcp/ros-mcp-server/blob/476591ac058f58cae810cc775e50b51f8d3d757c/tests/installation/test_uvx_install.py)

## 主要 Python 文件与入口符号

- [launch/launch_rosbridge.launch.py](https://github.com/robotmcp/ros-mcp-server/blob/476591ac058f58cae810cc775e50b51f8d3d757c/launch/launch_rosbridge.launch.py) · `generate_launch_description`
- [ros_mcp/integration.py](https://github.com/robotmcp/ros-mcp-server/blob/476591ac058f58cae810cc775e50b51f8d3d757c/ros_mcp/integration.py) · `register`
- [ros_mcp/main.py](https://github.com/robotmcp/ros-mcp-server/blob/476591ac058f58cae810cc775e50b51f8d3d757c/ros_mcp/main.py) · `parse_arguments`、`main`
- [ros_mcp/prompts/__init__.py](https://github.com/robotmcp/ros-mcp-server/blob/476591ac058f58cae810cc775e50b51f8d3d757c/ros_mcp/prompts/__init__.py) · `register_all_prompts`
- [ros_mcp/prompts/test_actions_tools.py](https://github.com/robotmcp/ros-mcp-server/blob/476591ac058f58cae810cc775e50b51f8d3d757c/ros_mcp/prompts/test_actions_tools.py) · `register_test_actions_tools_prompts`
- [ros_mcp/prompts/test_connection_tools.py](https://github.com/robotmcp/ros-mcp-server/blob/476591ac058f58cae810cc775e50b51f8d3d757c/ros_mcp/prompts/test_connection_tools.py) · `register_test_connection_tools_prompts`
- [ros_mcp/prompts/test_nodes_tools.py](https://github.com/robotmcp/ros-mcp-server/blob/476591ac058f58cae810cc775e50b51f8d3d757c/ros_mcp/prompts/test_nodes_tools.py) · `register_test_nodes_tools_prompts`
- [ros_mcp/prompts/test_parameters_tools.py](https://github.com/robotmcp/ros-mcp-server/blob/476591ac058f58cae810cc775e50b51f8d3d757c/ros_mcp/prompts/test_parameters_tools.py) · `register_test_parameters_tools_prompts`
- [ros_mcp/prompts/test_server_tools.py](https://github.com/robotmcp/ros-mcp-server/blob/476591ac058f58cae810cc775e50b51f8d3d757c/ros_mcp/prompts/test_server_tools.py) · `register_test_server_tools_prompts`
- [ros_mcp/prompts/test_services_tools.py](https://github.com/robotmcp/ros-mcp-server/blob/476591ac058f58cae810cc775e50b51f8d3d757c/ros_mcp/prompts/test_services_tools.py) · `register_test_services_tools_prompts`
- [ros_mcp/prompts/test_topics_tools.py](https://github.com/robotmcp/ros-mcp-server/blob/476591ac058f58cae810cc775e50b51f8d3d757c/ros_mcp/prompts/test_topics_tools.py) · `register_test_topics_tools_prompts`
- [ros_mcp/resources/__init__.py](https://github.com/robotmcp/ros-mcp-server/blob/476591ac058f58cae810cc775e50b51f8d3d757c/ros_mcp/resources/__init__.py) · `register_all_resources`
