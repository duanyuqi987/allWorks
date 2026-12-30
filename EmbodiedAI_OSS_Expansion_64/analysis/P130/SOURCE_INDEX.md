# P130 unitreerobotics/unitree_mujoco 上游源码入口

固定提交 `1eb6642e3f3fdfb7fb13a9794fd6a2dd93ea0e7d`，本次读取了 68 个实际检出文件。
Python 解析通过 7 个，失败 0 个。使用 Python 3.12.13。
本节是静态检查。执行官方案例、构建扩展和运行上游测试均以对应阶段的实测为准。

## 构建与环境清单

- [example/cpp/CMakeLists.txt](https://github.com/unitreerobotics/unitree_mujoco/blob/1eb6642e3f3fdfb7fb13a9794fd6a2dd93ea0e7d/example/cpp/CMakeLists.txt)
- [example/ros2/CMakeLists.txt](https://github.com/unitreerobotics/unitree_mujoco/blob/1eb6642e3f3fdfb7fb13a9794fd6a2dd93ea0e7d/example/ros2/CMakeLists.txt)
- [example/ros2/package.xml](https://github.com/unitreerobotics/unitree_mujoco/blob/1eb6642e3f3fdfb7fb13a9794fd6a2dd93ea0e7d/example/ros2/package.xml)
- [simulate/CMakeLists.txt](https://github.com/unitreerobotics/unitree_mujoco/blob/1eb6642e3f3fdfb7fb13a9794fd6a2dd93ea0e7d/simulate/CMakeLists.txt)

## 上游样例候选

- [example/cpp/stand_go2.cpp](https://github.com/unitreerobotics/unitree_mujoco/blob/1eb6642e3f3fdfb7fb13a9794fd6a2dd93ea0e7d/example/cpp/stand_go2.cpp)
- [example/python/stand_go2.py](https://github.com/unitreerobotics/unitree_mujoco/blob/1eb6642e3f3fdfb7fb13a9794fd6a2dd93ea0e7d/example/python/stand_go2.py)
- [example/ros2/src/motor_crc.cpp](https://github.com/unitreerobotics/unitree_mujoco/blob/1eb6642e3f3fdfb7fb13a9794fd6a2dd93ea0e7d/example/ros2/src/motor_crc.cpp)
- [example/ros2/src/stand_go2.cpp](https://github.com/unitreerobotics/unitree_mujoco/blob/1eb6642e3f3fdfb7fb13a9794fd6a2dd93ea0e7d/example/ros2/src/stand_go2.cpp)

## 上游测试候选

- [simulate_python/test/gamepad_test.py](https://github.com/unitreerobotics/unitree_mujoco/blob/1eb6642e3f3fdfb7fb13a9794fd6a2dd93ea0e7d/simulate_python/test/gamepad_test.py)
- [simulate_python/test/test_unitree_sdk2.py](https://github.com/unitreerobotics/unitree_mujoco/blob/1eb6642e3f3fdfb7fb13a9794fd6a2dd93ea0e7d/simulate_python/test/test_unitree_sdk2.py)

## 主要 Python 文件与入口符号

- [simulate_python/unitree_mujoco.py](https://github.com/unitreerobotics/unitree_mujoco/blob/1eb6642e3f3fdfb7fb13a9794fd6a2dd93ea0e7d/simulate_python/unitree_mujoco.py) · `SimulationThread`、`PhysicsViewerThread`
- [simulate_python/unitree_sdk2py_bridge.py](https://github.com/unitreerobotics/unitree_mujoco/blob/1eb6642e3f3fdfb7fb13a9794fd6a2dd93ea0e7d/simulate_python/unitree_sdk2py_bridge.py) · `UnitreeSdk2Bridge`、`ElasticBand`
- [terrain_tool/terrain_generator.py](https://github.com/unitreerobotics/unitree_mujoco/blob/1eb6642e3f3fdfb7fb13a9794fd6a2dd93ea0e7d/terrain_tool/terrain_generator.py) · `euler_to_quat`、`euler_to_rot`、`rot2d`、`rot3d`、`list_to_str`、`TerrainGenerator`
