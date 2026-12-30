# P108 ARISE-Initiative/robosuite 上游源码入口

固定提交 `5ce6643f3092639d08f7b0f90ed1c6a84f50552c`，本次读取了 160 个实际检出文件。
Python 解析通过 77 个，失败 0 个。使用 Python 3.12.13。
本节是静态检查。执行官方案例、构建扩展和运行上游测试均以对应阶段的实测为准。

## 构建与环境清单

- [docs/Makefile](https://github.com/ARISE-Initiative/robosuite/blob/5ce6643f3092639d08f7b0f90ed1c6a84f50552c/docs/Makefile)
- [pyproject.toml](https://github.com/ARISE-Initiative/robosuite/blob/5ce6643f3092639d08f7b0f90ed1c6a84f50552c/pyproject.toml)
- [requirements.txt](https://github.com/ARISE-Initiative/robosuite/blob/5ce6643f3092639d08f7b0f90ed1c6a84f50552c/requirements.txt)
- [robosuite/models/assets/bullet_data/panda_description/CMakeLists.txt](https://github.com/ARISE-Initiative/robosuite/blob/5ce6643f3092639d08f7b0f90ed1c6a84f50552c/robosuite/models/assets/bullet_data/panda_description/CMakeLists.txt)
- [robosuite/models/assets/bullet_data/panda_description/package.xml](https://github.com/ARISE-Initiative/robosuite/blob/5ce6643f3092639d08f7b0f90ed1c6a84f50552c/robosuite/models/assets/bullet_data/panda_description/package.xml)
- [robosuite/models/assets/bullet_data/sawyer_description/CMakeLists.txt](https://github.com/ARISE-Initiative/robosuite/blob/5ce6643f3092639d08f7b0f90ed1c6a84f50552c/robosuite/models/assets/bullet_data/sawyer_description/CMakeLists.txt)
- [robosuite/models/assets/bullet_data/sawyer_description/package.xml](https://github.com/ARISE-Initiative/robosuite/blob/5ce6643f3092639d08f7b0f90ed1c6a84f50552c/robosuite/models/assets/bullet_data/sawyer_description/package.xml)
- [setup.py](https://github.com/ARISE-Initiative/robosuite/blob/5ce6643f3092639d08f7b0f90ed1c6a84f50552c/setup.py)

## 上游样例候选

- [robosuite/demos/demo_collect_and_playback_data.py](https://github.com/ARISE-Initiative/robosuite/blob/5ce6643f3092639d08f7b0f90ed1c6a84f50552c/robosuite/demos/demo_collect_and_playback_data.py)
- [robosuite/demos/demo_composite_robot.py](https://github.com/ARISE-Initiative/robosuite/blob/5ce6643f3092639d08f7b0f90ed1c6a84f50552c/robosuite/demos/demo_composite_robot.py)
- [robosuite/demos/demo_control.py](https://github.com/ARISE-Initiative/robosuite/blob/5ce6643f3092639d08f7b0f90ed1c6a84f50552c/robosuite/demos/demo_control.py)
- [robosuite/demos/demo_device_control.py](https://github.com/ARISE-Initiative/robosuite/blob/5ce6643f3092639d08f7b0f90ed1c6a84f50552c/robosuite/demos/demo_device_control.py)
- [robosuite/demos/demo_domain_randomization.py](https://github.com/ARISE-Initiative/robosuite/blob/5ce6643f3092639d08f7b0f90ed1c6a84f50552c/robosuite/demos/demo_domain_randomization.py)
- [robosuite/demos/demo_gripper_interaction.py](https://github.com/ARISE-Initiative/robosuite/blob/5ce6643f3092639d08f7b0f90ed1c6a84f50552c/robosuite/demos/demo_gripper_interaction.py)
- [robosuite/demos/demo_gripper_selection.py](https://github.com/ARISE-Initiative/robosuite/blob/5ce6643f3092639d08f7b0f90ed1c6a84f50552c/robosuite/demos/demo_gripper_selection.py)
- [robosuite/demos/demo_gym_functionality.py](https://github.com/ARISE-Initiative/robosuite/blob/5ce6643f3092639d08f7b0f90ed1c6a84f50552c/robosuite/demos/demo_gym_functionality.py)
- [robosuite/demos/demo_multi_camera.py](https://github.com/ARISE-Initiative/robosuite/blob/5ce6643f3092639d08f7b0f90ed1c6a84f50552c/robosuite/demos/demo_multi_camera.py)
- [robosuite/demos/demo_random_action.py](https://github.com/ARISE-Initiative/robosuite/blob/5ce6643f3092639d08f7b0f90ed1c6a84f50552c/robosuite/demos/demo_random_action.py)
- [robosuite/demos/demo_renderers.py](https://github.com/ARISE-Initiative/robosuite/blob/5ce6643f3092639d08f7b0f90ed1c6a84f50552c/robosuite/demos/demo_renderers.py)
- [robosuite/demos/demo_segmentation.py](https://github.com/ARISE-Initiative/robosuite/blob/5ce6643f3092639d08f7b0f90ed1c6a84f50552c/robosuite/demos/demo_segmentation.py)

## 上游测试候选

- [tests/test_controllers/test_composite_controllers.py](https://github.com/ARISE-Initiative/robosuite/blob/5ce6643f3092639d08f7b0f90ed1c6a84f50552c/tests/test_controllers/test_composite_controllers.py)
- [tests/test_controllers/test_linear_interpolator.py](https://github.com/ARISE-Initiative/robosuite/blob/5ce6643f3092639d08f7b0f90ed1c6a84f50552c/tests/test_controllers/test_linear_interpolator.py)
- [tests/test_controllers/test_variable_impedance.py](https://github.com/ARISE-Initiative/robosuite/blob/5ce6643f3092639d08f7b0f90ed1c6a84f50552c/tests/test_controllers/test_variable_impedance.py)
- [tests/test_environments/test_action_playback.py](https://github.com/ARISE-Initiative/robosuite/blob/5ce6643f3092639d08f7b0f90ed1c6a84f50552c/tests/test_environments/test_action_playback.py)
- [tests/test_environments/test_all_environments.py](https://github.com/ARISE-Initiative/robosuite/blob/5ce6643f3092639d08f7b0f90ed1c6a84f50552c/tests/test_environments/test_all_environments.py)
- [tests/test_environments/test_camera_transforms.py](https://github.com/ARISE-Initiative/robosuite/blob/5ce6643f3092639d08f7b0f90ed1c6a84f50552c/tests/test_environments/test_camera_transforms.py)
- [tests/test_environments/test_env_determinism.py](https://github.com/ARISE-Initiative/robosuite/blob/5ce6643f3092639d08f7b0f90ed1c6a84f50552c/tests/test_environments/test_env_determinism.py)
- [tests/test_grippers/test_all_grippers.py](https://github.com/ARISE-Initiative/robosuite/blob/5ce6643f3092639d08f7b0f90ed1c6a84f50552c/tests/test_grippers/test_all_grippers.py)
- [tests/test_grippers/test_jaco_threefinger.py](https://github.com/ARISE-Initiative/robosuite/blob/5ce6643f3092639d08f7b0f90ed1c6a84f50552c/tests/test_grippers/test_jaco_threefinger.py)
- [tests/test_grippers/test_panda_gripper.py](https://github.com/ARISE-Initiative/robosuite/blob/5ce6643f3092639d08f7b0f90ed1c6a84f50552c/tests/test_grippers/test_panda_gripper.py)
- [tests/test_grippers/test_rethink_gripper.py](https://github.com/ARISE-Initiative/robosuite/blob/5ce6643f3092639d08f7b0f90ed1c6a84f50552c/tests/test_grippers/test_rethink_gripper.py)
- [tests/test_grippers/test_robotiq_140.py](https://github.com/ARISE-Initiative/robosuite/blob/5ce6643f3092639d08f7b0f90ed1c6a84f50552c/tests/test_grippers/test_robotiq_140.py)

## 主要 Python 文件与入口符号

- [robosuite/devices/device.py](https://github.com/ARISE-Initiative/robosuite/blob/5ce6643f3092639d08f7b0f90ed1c6a84f50552c/robosuite/devices/device.py) · `Device`
- [robosuite/devices/dualsense.py](https://github.com/ARISE-Initiative/robosuite/blob/5ce6643f3092639d08f7b0f90ed1c6a84f50552c/robosuite/devices/dualsense.py) · `ConnectionType`、`scale_to_control`、`DSState`、`DualSense`、`parse_usb_report`、`parse_bt01_report`
- [robosuite/devices/keyboard.py](https://github.com/ARISE-Initiative/robosuite/blob/5ce6643f3092639d08f7b0f90ed1c6a84f50552c/robosuite/devices/keyboard.py) · `Keyboard`
- [robosuite/devices/mjgui.py](https://github.com/ARISE-Initiative/robosuite/blob/5ce6643f3092639d08f7b0f90ed1c6a84f50552c/robosuite/devices/mjgui.py) · `set_mocap_pose`、`get_mocap_pose`、`MJGUI`
- [robosuite/devices/spacemouse.py](https://github.com/ARISE-Initiative/robosuite/blob/5ce6643f3092639d08f7b0f90ed1c6a84f50552c/robosuite/devices/spacemouse.py) · `to_int16`、`scale_to_control`、`convert`、`SpaceMouse`
- [robosuite/environments/base.py](https://github.com/ARISE-Initiative/robosuite/blob/5ce6643f3092639d08f7b0f90ed1c6a84f50552c/robosuite/environments/base.py) · `register_env`、`make`、`EnvMeta`、`MujocoEnv`
- [robosuite/environments/robot_env.py](https://github.com/ARISE-Initiative/robosuite/blob/5ce6643f3092639d08f7b0f90ed1c6a84f50552c/robosuite/environments/robot_env.py) · `RobotEnv`
- [robosuite/renderers/base.py](https://github.com/ARISE-Initiative/robosuite/blob/5ce6643f3092639d08f7b0f90ed1c6a84f50552c/robosuite/renderers/base.py) · `load_renderer_config`、`Renderer`
- [robosuite/renderers/base_parser.py](https://github.com/ARISE-Initiative/robosuite/blob/5ce6643f3092639d08f7b0f90ed1c6a84f50552c/robosuite/renderers/base_parser.py) · `BaseParser`
- [robosuite/robots/__init__.py](https://github.com/ARISE-Initiative/robosuite/blob/5ce6643f3092639d08f7b0f90ed1c6a84f50552c/robosuite/robots/__init__.py) · `register_robot_class`
- [robosuite/robots/fixed_base_robot.py](https://github.com/ARISE-Initiative/robosuite/blob/5ce6643f3092639d08f7b0f90ed1c6a84f50552c/robosuite/robots/fixed_base_robot.py) · `FixedBaseRobot`
- [robosuite/robots/legged_robot.py](https://github.com/ARISE-Initiative/robosuite/blob/5ce6643f3092639d08f7b0f90ed1c6a84f50552c/robosuite/robots/legged_robot.py) · `LeggedRobot`
