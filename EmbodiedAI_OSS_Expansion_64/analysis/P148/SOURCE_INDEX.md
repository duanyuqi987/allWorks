# P148 Improbable-AI/walk-these-ways 上游源码入口

固定提交 `0e7236bdc81ce855cbe3d70345a7899452bdeb1c`，本次读取了 82 个实际检出文件。
Python 解析通过 65 个，失败 0 个。使用 Python 3.12.13。
本节是静态检查。执行官方案例、构建扩展和运行上游测试均以对应阶段的实测为准。

## 构建与环境清单

- [go1_gym_deploy/docker/Makefile](https://github.com/Improbable-AI/walk-these-ways/blob/0e7236bdc81ce855cbe3d70345a7899452bdeb1c/go1_gym_deploy/docker/Makefile)
- [go1_gym_deploy/setup.py](https://github.com/Improbable-AI/walk-these-ways/blob/0e7236bdc81ce855cbe3d70345a7899452bdeb1c/go1_gym_deploy/setup.py)
- [setup.py](https://github.com/Improbable-AI/walk-these-ways/blob/0e7236bdc81ce855cbe3d70345a7899452bdeb1c/setup.py)

## 上游样例候选

当前检出范围内未发现。

## 上游测试候选

- [go1_gym_deploy/tests/__init__.py](https://github.com/Improbable-AI/walk-these-ways/blob/0e7236bdc81ce855cbe3d70345a7899452bdeb1c/go1_gym_deploy/tests/__init__.py)
- [go1_gym_deploy/tests/check_camera_msgs.py](https://github.com/Improbable-AI/walk-these-ways/blob/0e7236bdc81ce855cbe3d70345a7899452bdeb1c/go1_gym_deploy/tests/check_camera_msgs.py)

## 主要 Python 文件与入口符号

- [scripts/play.py](https://github.com/Improbable-AI/walk-these-ways/blob/0e7236bdc81ce855cbe3d70345a7899452bdeb1c/scripts/play.py) · `load_policy`、`load_env`、`play_go1`
- [scripts/test.py](https://github.com/Improbable-AI/walk-these-ways/blob/0e7236bdc81ce855cbe3d70345a7899452bdeb1c/scripts/test.py) · `run_env`
- [scripts/train.py](https://github.com/Improbable-AI/walk-these-ways/blob/0e7236bdc81ce855cbe3d70345a7899452bdeb1c/scripts/train.py) · `train_go1`
- [go1_gym/utils/math_utils.py](https://github.com/Improbable-AI/walk-these-ways/blob/0e7236bdc81ce855cbe3d70345a7899452bdeb1c/go1_gym/utils/math_utils.py) · `quat_apply_yaw`、`wrap_to_pi`、`torch_rand_sqrt_float`、`get_scale_shift`
- [go1_gym/utils/terrain.py](https://github.com/Improbable-AI/walk-these-ways/blob/0e7236bdc81ce855cbe3d70345a7899452bdeb1c/go1_gym/utils/terrain.py) · `Terrain`
- [go1_gym_deploy/envs/history_wrapper.py](https://github.com/Improbable-AI/walk-these-ways/blob/0e7236bdc81ce855cbe3d70345a7899452bdeb1c/go1_gym_deploy/envs/history_wrapper.py) · `HistoryWrapper`
- [go1_gym_deploy/envs/lcm_agent.py](https://github.com/Improbable-AI/walk-these-ways/blob/0e7236bdc81ce855cbe3d70345a7899452bdeb1c/go1_gym_deploy/envs/lcm_agent.py) · `class_to_dict`、`LCMAgent`
- [go1_gym_deploy/lcm_types/camera_message_lcmt.py](https://github.com/Improbable-AI/walk-these-ways/blob/0e7236bdc81ce855cbe3d70345a7899452bdeb1c/go1_gym_deploy/lcm_types/camera_message_lcmt.py) · `camera_message_lcmt`
- [go1_gym_deploy/lcm_types/camera_message_rect_wide.py](https://github.com/Improbable-AI/walk-these-ways/blob/0e7236bdc81ce855cbe3d70345a7899452bdeb1c/go1_gym_deploy/lcm_types/camera_message_rect_wide.py) · `camera_message_rect_wide`
- [go1_gym_deploy/lcm_types/leg_control_data_lcmt.py](https://github.com/Improbable-AI/walk-these-ways/blob/0e7236bdc81ce855cbe3d70345a7899452bdeb1c/go1_gym_deploy/lcm_types/leg_control_data_lcmt.py) · `leg_control_data_lcmt`
- [go1_gym_deploy/lcm_types/pd_tau_targets_lcmt.py](https://github.com/Improbable-AI/walk-these-ways/blob/0e7236bdc81ce855cbe3d70345a7899452bdeb1c/go1_gym_deploy/lcm_types/pd_tau_targets_lcmt.py) · `pd_tau_targets_lcmt`
- [go1_gym_deploy/lcm_types/rc_command_lcmt.py](https://github.com/Improbable-AI/walk-these-ways/blob/0e7236bdc81ce855cbe3d70345a7899452bdeb1c/go1_gym_deploy/lcm_types/rc_command_lcmt.py) · `rc_command_lcmt`
