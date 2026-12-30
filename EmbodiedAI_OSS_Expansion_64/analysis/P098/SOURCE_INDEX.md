# P098 google-deepmind/dm_control 上游源码入口

固定提交 `45eab8c8187dcc87cb460cceb336c6da6a363226`，本次读取了 160 个实际检出文件。
Python 解析通过 31 个，失败 0 个。使用 Python 3.12.13。
本节是静态检查。执行官方案例、构建扩展和运行上游测试均以对应阶段的实测为准。

## 构建与环境清单

当前检出范围内未发现。

## 上游样例候选

- [dm_control/suite/demos/mocap_demo.py](https://github.com/google-deepmind/dm_control/blob/45eab8c8187dcc87cb460cceb336c6da6a363226/dm_control/suite/demos/mocap_demo.py)

## 上游测试候选

当前检出范围内未发现。

## 主要 Python 文件与入口符号

- [dm_control/rl/control.py](https://github.com/google-deepmind/dm_control/blob/45eab8c8187dcc87cb460cceb336c6da6a363226/dm_control/rl/control.py) · `Environment`、`compute_n_steps`、`_spec_from_observation`、`Physics`、`PhysicsError`、`Task`
- [dm_control/rl/control_test.py](https://github.com/google-deepmind/dm_control/blob/45eab8c8187dcc87cb460cceb336c6da6a363226/dm_control/rl/control_test.py) · `EnvironmentTest`、`ComputeNStepsTest`
- [dm_control/suite/__init__.py](https://github.com/google-deepmind/dm_control/blob/45eab8c8187dcc87cb460cceb336c6da6a363226/dm_control/suite/__init__.py) · `_get_tasks`、`_get_tasks_by_domain`、`load`、`build_environment`
- [dm_control/suite/acrobot.py](https://github.com/google-deepmind/dm_control/blob/45eab8c8187dcc87cb460cceb336c6da6a363226/dm_control/suite/acrobot.py) · `get_model_and_assets`、`swingup`、`swingup_sparse`、`Physics`、`Balance`
- [dm_control/suite/ball_in_cup.py](https://github.com/google-deepmind/dm_control/blob/45eab8c8187dcc87cb460cceb336c6da6a363226/dm_control/suite/ball_in_cup.py) · `get_model_and_assets`、`catch`、`Physics`、`BallInCup`
- [dm_control/suite/base.py](https://github.com/google-deepmind/dm_control/blob/45eab8c8187dcc87cb460cceb336c6da6a363226/dm_control/suite/base.py) · `Task`、`_set_reward_colors`
- [dm_control/suite/cartpole.py](https://github.com/google-deepmind/dm_control/blob/45eab8c8187dcc87cb460cceb336c6da6a363226/dm_control/suite/cartpole.py) · `get_model_and_assets`、`balance`、`balance_sparse`、`swingup`、`swingup_sparse`、`two_poles`
- [dm_control/suite/cheetah.py](https://github.com/google-deepmind/dm_control/blob/45eab8c8187dcc87cb460cceb336c6da6a363226/dm_control/suite/cheetah.py) · `get_model_and_assets`、`run`、`Physics`、`Cheetah`
- [dm_control/suite/dog.py](https://github.com/google-deepmind/dm_control/blob/45eab8c8187dcc87cb460cceb336c6da6a363226/dm_control/suite/dog.py) · `make_model`、`get_model_and_assets`、`stand`、`walk`、`trot`、`run`
- [dm_control/suite/explore.py](https://github.com/google-deepmind/dm_control/blob/45eab8c8187dcc87cb460cceb336c6da6a363226/dm_control/suite/explore.py) · `prompt_environment_name`、`main`
- [dm_control/suite/finger.py](https://github.com/google-deepmind/dm_control/blob/45eab8c8187dcc87cb460cceb336c6da6a363226/dm_control/suite/finger.py) · `get_model_and_assets`、`spin`、`turn_easy`、`turn_hard`、`Physics`、`Spin`
- [dm_control/suite/fish.py](https://github.com/google-deepmind/dm_control/blob/45eab8c8187dcc87cb460cceb336c6da6a363226/dm_control/suite/fish.py) · `get_model_and_assets`、`upright`、`swim`、`Physics`、`Upright`、`Swim`
