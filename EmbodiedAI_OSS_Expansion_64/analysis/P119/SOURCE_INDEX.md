# P119 ZiwenZhuang/parkour 上游源码入口

固定提交 `5e1f4136f7fec9dac2741add63ca58d32090666f`，本次读取了 149 个实际检出文件。
Python 解析通过 102 个，失败 0 个。使用 Python 3.12.13。
本节是静态检查。执行官方案例、构建扩展和运行上游测试均以对应阶段的实测为准。

## 构建与环境清单

- [legged_gym/setup.py](https://github.com/ZiwenZhuang/parkour/blob/5e1f4136f7fec9dac2741add63ca58d32090666f/legged_gym/setup.py)
- [rsl_rl/setup.py](https://github.com/ZiwenZhuang/parkour/blob/5e1f4136f7fec9dac2741add63ca58d32090666f/rsl_rl/setup.py)

## 上游样例候选

当前检出范围内未发现。

## 上游测试候选

- [legged_gym/legged_gym/tests/test_env.py](https://github.com/ZiwenZhuang/parkour/blob/5e1f4136f7fec9dac2741add63ca58d32090666f/legged_gym/legged_gym/tests/test_env.py)

## 主要 Python 文件与入口符号

- [legged_gym/legged_gym/debugger.py](https://github.com/ZiwenZhuang/parkour/blob/5e1f4136f7fec9dac2741add63ca58d32090666f/legged_gym/legged_gym/debugger.py) · `break_into_debugger_`、`break_into_debugger`
- [onboard_codes/go1/a1_real.py](https://github.com/ZiwenZhuang/parkour/blob/5e1f4136f7fec9dac2741add63ca58d32090666f/onboard_codes/go1/a1_real.py) · `resize2d`、`quat_rotate_inverse`、`UnitreeA1Real`
- [onboard_codes/go1/a1_ros_run.py](https://github.com/ZiwenZhuang/parkour/blob/5e1f4136f7fec9dac2741add63ca58d32090666f/onboard_codes/go1/a1_ros_run.py) · `handle_forward_depth`、`StandOnlyModel`、`load_walk_policy`、`standup_procedure`、`SkilledA1Real`、`main`
- [onboard_codes/go1/a1_visual_embedding.py](https://github.com/ZiwenZhuang/parkour/blob/5e1f4136f7fec9dac2741add63ca58d32090666f/onboard_codes/go1/a1_visual_embedding.py) · `get_encoder_script`、`get_input_filter`、`get_started_pipeline`、`main`
- [onboard_codes/go1/go1_visual_embedding.py](https://github.com/ZiwenZhuang/parkour/blob/5e1f4136f7fec9dac2741add63ca58d32090666f/onboard_codes/go1/go1_visual_embedding.py) · `get_encoder_script`、`get_input_filter`、`get_started_pipeline`、`main`
- [onboard_codes/go2/go2_run.py](https://github.com/ZiwenZhuang/parkour/blob/5e1f4136f7fec9dac2741add63ca58d32090666f/onboard_codes/go2/go2_run.py) · `ZeroActModel`、`Go2Node`、`main`
- [onboard_codes/go2/go2_visual.py](https://github.com/ZiwenZhuang/parkour/blob/5e1f4136f7fec9dac2741add63ca58d32090666f/onboard_codes/go2/go2_visual.py) · `resize2d`、`VisualHandlerNode`、`main`
- [onboard_codes/go2/unitree_ros2_real.py](https://github.com/ZiwenZhuang/parkour/blob/5e1f4136f7fec9dac2741add63ca58d32090666f/onboard_codes/go2/unitree_ros2_real.py) · `quat_from_euler_xyz`、`quat_rotate_inverse`、`copysign`、`get_euler_xyz`、`RobotCfgs`、`UnitreeRos2Real`
- [legged_gym/legged_gym/scripts/clear_dataset.py](https://github.com/ZiwenZhuang/parkour/blob/5e1f4136f7fec9dac2741add63ca58d32090666f/legged_gym/legged_gym/scripts/clear_dataset.py) · `main`
- [legged_gym/legged_gym/scripts/collect.py](https://github.com/ZiwenZhuang/parkour/blob/5e1f4136f7fec9dac2741add63ca58d32090666f/legged_gym/legged_gym/scripts/collect.py) · `main`
- [legged_gym/legged_gym/scripts/play.py](https://github.com/ZiwenZhuang/parkour/blob/5e1f4136f7fec9dac2741add63ca58d32090666f/legged_gym/legged_gym/scripts/play.py) · `create_recording_camera`、`play`
- [legged_gym/legged_gym/scripts/train.py](https://github.com/ZiwenZhuang/parkour/blob/5e1f4136f7fec9dac2741add63ca58d32090666f/legged_gym/legged_gym/scripts/train.py) · `train`
