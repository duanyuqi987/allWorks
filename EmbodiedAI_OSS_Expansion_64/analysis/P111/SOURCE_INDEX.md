# P111 Farama-Foundation/Gymnasium-Robotics 上游源码入口

固定提交 `88c1c3704d46e691f352af35b3d1d7f6deb1a822`，本次读取了 156 个实际检出文件。
Python 解析通过 97 个，失败 0 个。使用 Python 3.12.13。
本节是静态检查。执行官方案例、构建扩展和运行上游测试均以对应阶段的实测为准。

## 构建与环境清单

- [docs/Makefile](https://github.com/Farama-Foundation/Gymnasium-Robotics/blob/88c1c3704d46e691f352af35b3d1d7f6deb1a822/docs/Makefile)
- [docs/requirements.txt](https://github.com/Farama-Foundation/Gymnasium-Robotics/blob/88c1c3704d46e691f352af35b3d1d7f6deb1a822/docs/requirements.txt)
- [pyproject.toml](https://github.com/Farama-Foundation/Gymnasium-Robotics/blob/88c1c3704d46e691f352af35b3d1d7f6deb1a822/pyproject.toml)
- [setup.py](https://github.com/Farama-Foundation/Gymnasium-Robotics/blob/88c1c3704d46e691f352af35b3d1d7f6deb1a822/setup.py)

## 上游样例候选

当前检出范围内未发现。

## 上游测试候选

- [tests/__init__.py](https://github.com/Farama-Foundation/Gymnasium-Robotics/blob/88c1c3704d46e691f352af35b3d1d7f6deb1a822/tests/__init__.py)
- [tests/conftest.py](https://github.com/Farama-Foundation/Gymnasium-Robotics/blob/88c1c3704d46e691f352af35b3d1d7f6deb1a822/tests/conftest.py)
- [tests/envs/MaMuJoCo/test_MaMuJoCo.py](https://github.com/Farama-Foundation/Gymnasium-Robotics/blob/88c1c3704d46e691f352af35b3d1d7f6deb1a822/tests/envs/MaMuJoCo/test_MaMuJoCo.py)
- [tests/envs/__init__.py](https://github.com/Farama-Foundation/Gymnasium-Robotics/blob/88c1c3704d46e691f352af35b3d1d7f6deb1a822/tests/envs/__init__.py)
- [tests/envs/adroit_hand/test_adroit_hammer.py](https://github.com/Farama-Foundation/Gymnasium-Robotics/blob/88c1c3704d46e691f352af35b3d1d7f6deb1a822/tests/envs/adroit_hand/test_adroit_hammer.py)
- [tests/envs/adroit_hand/test_adroit_relocate.py](https://github.com/Farama-Foundation/Gymnasium-Robotics/blob/88c1c3704d46e691f352af35b3d1d7f6deb1a822/tests/envs/adroit_hand/test_adroit_relocate.py)
- [tests/envs/franka_kitchen/test_kitchen_env.py](https://github.com/Farama-Foundation/Gymnasium-Robotics/blob/88c1c3704d46e691f352af35b3d1d7f6deb1a822/tests/envs/franka_kitchen/test_kitchen_env.py)
- [tests/envs/hand/__init__.py](https://github.com/Farama-Foundation/Gymnasium-Robotics/blob/88c1c3704d46e691f352af35b3d1d7f6deb1a822/tests/envs/hand/__init__.py)
- [tests/envs/hand/test_manipulate.py](https://github.com/Farama-Foundation/Gymnasium-Robotics/blob/88c1c3704d46e691f352af35b3d1d7f6deb1a822/tests/envs/hand/test_manipulate.py)
- [tests/envs/hand/test_manipulate_touch_sensors.py](https://github.com/Farama-Foundation/Gymnasium-Robotics/blob/88c1c3704d46e691f352af35b3d1d7f6deb1a822/tests/envs/hand/test_manipulate_touch_sensors.py)
- [tests/envs/hand/test_reach.py](https://github.com/Farama-Foundation/Gymnasium-Robotics/blob/88c1c3704d46e691f352af35b3d1d7f6deb1a822/tests/envs/hand/test_reach.py)
- [tests/envs/maze/test_ant_maze.py](https://github.com/Farama-Foundation/Gymnasium-Robotics/blob/88c1c3704d46e691f352af35b3d1d7f6deb1a822/tests/envs/maze/test_ant_maze.py)

## 主要 Python 文件与入口符号

- [setup.py](https://github.com/Farama-Foundation/Gymnasium-Robotics/blob/88c1c3704d46e691f352af35b3d1d7f6deb1a822/setup.py) · `get_version`、`get_description`
- [docs/conf.py](https://github.com/Farama-Foundation/Gymnasium-Robotics/blob/88c1c3704d46e691f352af35b3d1d7f6deb1a822/docs/conf.py) · `add_agent_links`、`setup`
- [gymnasium_robotics/__init__.py](https://github.com/Farama-Foundation/Gymnasium-Robotics/blob/88c1c3704d46e691f352af35b3d1d7f6deb1a822/gymnasium_robotics/__init__.py) · `register_robotics_envs`
- [gymnasium_robotics/core.py](https://github.com/Farama-Foundation/Gymnasium-Robotics/blob/88c1c3704d46e691f352af35b3d1d7f6deb1a822/gymnasium_robotics/core.py) · `GoalEnv`
- [docs/_scripts/utils.py](https://github.com/Farama-Foundation/Gymnasium-Robotics/blob/88c1c3704d46e691f352af35b3d1d7f6deb1a822/docs/_scripts/utils.py) · `trim`
- [gymnasium_robotics/envs/robot_env.py](https://github.com/Farama-Foundation/Gymnasium-Robotics/blob/88c1c3704d46e691f352af35b3d1d7f6deb1a822/gymnasium_robotics/envs/robot_env.py) · `BaseRobotEnv`、`MujocoRobotEnv`、`MujocoPyRobotEnv`
- [gymnasium_robotics/utils/mujoco_py_utils.py](https://github.com/Farama-Foundation/Gymnasium-Robotics/blob/88c1c3704d46e691f352af35b3d1d7f6deb1a822/gymnasium_robotics/utils/mujoco_py_utils.py) · `robot_get_obs`、`ctrl_set_action`、`mocap_set_action`、`reset_mocap_welds`、`reset_mocap2body_xpos`
- [gymnasium_robotics/utils/mujoco_utils.py](https://github.com/Farama-Foundation/Gymnasium-Robotics/blob/88c1c3704d46e691f352af35b3d1d7f6deb1a822/gymnasium_robotics/utils/mujoco_utils.py) · `robot_get_obs`、`ctrl_set_action`、`mocap_set_action`、`reset_mocap_welds`、`reset_mocap2body_xpos`、`get_site_jacp`
- [gymnasium_robotics/utils/rotations.py](https://github.com/Farama-Foundation/Gymnasium-Robotics/blob/88c1c3704d46e691f352af35b3d1d7f6deb1a822/gymnasium_robotics/utils/rotations.py) · `euler2mat`、`euler2quat`、`mat2euler`、`mat2quat`、`quat2euler`、`subtract_euler`
- [gymnasium_robotics/envs/adroit_hand/adroit_door.py](https://github.com/Farama-Foundation/Gymnasium-Robotics/blob/88c1c3704d46e691f352af35b3d1d7f6deb1a822/gymnasium_robotics/envs/adroit_hand/adroit_door.py) · `AdroitHandDoorEnv`
- [gymnasium_robotics/envs/adroit_hand/adroit_hammer.py](https://github.com/Farama-Foundation/Gymnasium-Robotics/blob/88c1c3704d46e691f352af35b3d1d7f6deb1a822/gymnasium_robotics/envs/adroit_hand/adroit_hammer.py) · `AdroitHandHammerEnv`
- [gymnasium_robotics/envs/adroit_hand/adroit_pen.py](https://github.com/Farama-Foundation/Gymnasium-Robotics/blob/88c1c3704d46e691f352af35b3d1d7f6deb1a822/gymnasium_robotics/envs/adroit_hand/adroit_pen.py) · `AdroitHandPenEnv`
