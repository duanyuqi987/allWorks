# P113 chengxuxin/extreme-parkour 上游源码入口

固定提交 `d2ffe27ba59a3229fad22a9fc94c38010bb1f519`，本次读取了 69 个实际检出文件。
Python 解析通过 50 个，失败 0 个。使用 Python 3.12.13。
本节是静态检查。执行官方案例、构建扩展和运行上游测试均以对应阶段的实测为准。

## 构建与环境清单

- [legged_gym/requirements.txt](https://github.com/chengxuxin/extreme-parkour/blob/d2ffe27ba59a3229fad22a9fc94c38010bb1f519/legged_gym/requirements.txt)
- [legged_gym/setup.py](https://github.com/chengxuxin/extreme-parkour/blob/d2ffe27ba59a3229fad22a9fc94c38010bb1f519/legged_gym/setup.py)
- [rsl_rl/setup.py](https://github.com/chengxuxin/extreme-parkour/blob/d2ffe27ba59a3229fad22a9fc94c38010bb1f519/rsl_rl/setup.py)

## 上游样例候选

当前检出范围内未发现。

## 上游测试候选

- [legged_gym/legged_gym/tests/test_env.py](https://github.com/chengxuxin/extreme-parkour/blob/d2ffe27ba59a3229fad22a9fc94c38010bb1f519/legged_gym/legged_gym/tests/test_env.py)

## 主要 Python 文件与入口符号

- [legged_gym/legged_gym/scripts/evaluate.py](https://github.com/chengxuxin/extreme-parkour/blob/d2ffe27ba59a3229fad22a9fc94c38010bb1f519/legged_gym/legged_gym/scripts/evaluate.py) · `get_load_path`、`play`
- [legged_gym/legged_gym/scripts/fetch.py](https://github.com/chengxuxin/extreme-parkour/blob/d2ffe27ba59a3229fad22a9fc94c38010bb1f519/legged_gym/legged_gym/scripts/fetch.py) · `main`
- [legged_gym/legged_gym/scripts/play.py](https://github.com/chengxuxin/extreme-parkour/blob/d2ffe27ba59a3229fad22a9fc94c38010bb1f519/legged_gym/legged_gym/scripts/play.py) · `get_load_path`、`play`
- [legged_gym/legged_gym/scripts/save_jit.py](https://github.com/chengxuxin/extreme-parkour/blob/d2ffe27ba59a3229fad22a9fc94c38010bb1f519/legged_gym/legged_gym/scripts/save_jit.py) · `get_load_path`、`HardwareVisionNN`、`play`
- [legged_gym/legged_gym/scripts/train.py](https://github.com/chengxuxin/extreme-parkour/blob/d2ffe27ba59a3229fad22a9fc94c38010bb1f519/legged_gym/legged_gym/scripts/train.py) · `train`
- [legged_gym/legged_gym/scripts/visualize.py](https://github.com/chengxuxin/extreme-parkour/blob/d2ffe27ba59a3229fad22a9fc94c38010bb1f519/legged_gym/legged_gym/scripts/visualize.py) · `state_coverage`
- [legged_gym/legged_gym/utils/helpers.py](https://github.com/chengxuxin/extreme-parkour/blob/d2ffe27ba59a3229fad22a9fc94c38010bb1f519/legged_gym/legged_gym/utils/helpers.py) · `class_to_dict`、`update_class_from_dict`、`set_seed`、`parse_sim_params`、`get_load_path`、`update_cfg_from_args`
- [legged_gym/legged_gym/utils/logger.py](https://github.com/chengxuxin/extreme-parkour/blob/d2ffe27ba59a3229fad22a9fc94c38010bb1f519/legged_gym/legged_gym/utils/logger.py) · `Logger`
- [legged_gym/legged_gym/utils/math.py](https://github.com/chengxuxin/extreme-parkour/blob/d2ffe27ba59a3229fad22a9fc94c38010bb1f519/legged_gym/legged_gym/utils/math.py) · `quat_apply_yaw`、`wrap_to_pi`、`torch_rand_sqrt_float`、`torch_rand_int`、`sample_unit_vector`
- [legged_gym/legged_gym/utils/storage.py](https://github.com/chengxuxin/extreme-parkour/blob/d2ffe27ba59a3229fad22a9fc94c38010bb1f519/legged_gym/legged_gym/utils/storage.py) · `ObsStorage`、`RolloutStorage`
- [legged_gym/legged_gym/utils/task_registry.py](https://github.com/chengxuxin/extreme-parkour/blob/d2ffe27ba59a3229fad22a9fc94c38010bb1f519/legged_gym/legged_gym/utils/task_registry.py) · `TaskRegistry`
- [legged_gym/legged_gym/utils/terrain.py](https://github.com/chengxuxin/extreme-parkour/blob/d2ffe27ba59a3229fad22a9fc94c38010bb1f519/legged_gym/legged_gym/utils/terrain.py) · `Terrain`、`gap_terrain`、`gap_parkour_terrain`、`parkour_terrain`、`parkour_gap_terrain`、`parkour_hurdle_terrain`
