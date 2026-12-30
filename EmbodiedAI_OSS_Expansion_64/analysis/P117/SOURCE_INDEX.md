# P117 silvery107/rl-mpc-locomotion 上游源码入口

固定提交 `df944efacdd403c05600907a3866dfe400f6d067`，本次读取了 147 个实际检出文件。
Python 解析通过 48 个，失败 0 个。使用 Python 3.12.13。
本节是静态检查。执行官方案例、构建扩展和运行上游测试均以对应阶段的实测为准。

## 构建与环境清单

- [environment.yml](https://github.com/silvery107/rl-mpc-locomotion/blob/df944efacdd403c05600907a3866dfe400f6d067/environment.yml)
- [setup.py](https://github.com/silvery107/rl-mpc-locomotion/blob/df944efacdd403c05600907a3866dfe400f6d067/setup.py)

## 上游样例候选

- [extern/osqp/examples/osqp_demo.c](https://github.com/silvery107/rl-mpc-locomotion/blob/df944efacdd403c05600907a3866dfe400f6d067/extern/osqp/examples/osqp_demo.c)
- [extern/osqp/lin_sys/direct/qdldl/qdldl_sources/examples/example.c](https://github.com/silvery107/rl-mpc-locomotion/blob/df944efacdd403c05600907a3866dfe400f6d067/extern/osqp/lin_sys/direct/qdldl/qdldl_sources/examples/example.c)

## 上游测试候选

- [extern/osqp/lin_sys/direct/qdldl/qdldl_sources/tests/qdldl_tester.c](https://github.com/silvery107/rl-mpc-locomotion/blob/df944efacdd403c05600907a3866dfe400f6d067/extern/osqp/lin_sys/direct/qdldl/qdldl_sources/tests/qdldl_tester.c)
- [extern/osqp/tests/custom_memory/custom_memory.c](https://github.com/silvery107/rl-mpc-locomotion/blob/df944efacdd403c05600907a3866dfe400f6d067/extern/osqp/tests/custom_memory/custom_memory.c)
- [extern/osqp/tests/osqp_tester.c](https://github.com/silvery107/rl-mpc-locomotion/blob/df944efacdd403c05600907a3866dfe400f6d067/extern/osqp/tests/osqp_tester.c)
- [test/MPC_terrain_show.py](https://github.com/silvery107/rl-mpc-locomotion/blob/df944efacdd403c05600907a3866dfe400f6d067/test/MPC_terrain_show.py)
- [test/RL_MPC_show.py](https://github.com/silvery107/rl-mpc-locomotion/blob/df944efacdd403c05600907a3866dfe400f6d067/test/RL_MPC_show.py)
- [test/simulator_test.py](https://github.com/silvery107/rl-mpc-locomotion/blob/df944efacdd403c05600907a3866dfe400f6d067/test/simulator_test.py)

## 主要 Python 文件与入口符号

- [RL_MPC_Locomotion.py](https://github.com/silvery107/rl-mpc-locomotion/blob/df944efacdd403c05600907a3866dfe400f6d067/RL_MPC_Locomotion.py) · `main`
- [setup.py](https://github.com/silvery107/rl-mpc-locomotion/blob/df944efacdd403c05600907a3866dfe400f6d067/setup.py) · `parallelCCompile`
- [MPC_Controller/Logger.py](https://github.com/silvery107/rl-mpc-locomotion/blob/df944efacdd403c05600907a3866dfe400f6d067/MPC_Controller/Logger.py) · `Logger`
- [MPC_Controller/Parameters.py](https://github.com/silvery107/rl-mpc-locomotion/blob/df944efacdd403c05600907a3866dfe400f6d067/MPC_Controller/Parameters.py) · `Parameters`
- [MPC_Controller/utils.py](https://github.com/silvery107/rl-mpc-locomotion/blob/df944efacdd403c05600907a3866dfe400f6d067/MPC_Controller/utils.py) · `ControllerType`、`GaitType`、`FSM_StateName`、`FSM_OperatingMode`、`getSideSign`
- [RL_Environment/WeightPolicy.py](https://github.com/silvery107/rl-mpc-locomotion/blob/df944efacdd403c05600907a3866dfe400f6d067/RL_Environment/WeightPolicy.py) · `WeightPolicy`
- [RL_Environment/gamepad_reader.py](https://github.com/silvery107/rl-mpc-locomotion/blob/df944efacdd403c05600907a3866dfe400f6d067/RL_Environment/gamepad_reader.py) · `_interpolate`、`Gamepad`、`main`
- [RL_Environment/sim_utils.py](https://github.com/silvery107/rl-mpc-locomotion/blob/df944efacdd403c05600907a3866dfe400f6d067/RL_Environment/sim_utils.py) · `acquire_sim`、`load_asset`、`create_envs`、`create_asset_force_sensor`、`get_force_sensor`、`add_viewer`
- [RL_Environment/train.py](https://github.com/silvery107/rl-mpc-locomotion/blob/df944efacdd403c05600907a3866dfe400f6d067/RL_Environment/train.py) · `launch_hydra`
- [MPC_Controller/FSM_states/ControlFSM.py](https://github.com/silvery107/rl-mpc-locomotion/blob/df944efacdd403c05600907a3866dfe400f6d067/MPC_Controller/FSM_states/ControlFSM.py) · `FSM_StatesList`、`ControlFSM`
- [MPC_Controller/FSM_states/ControlFSMData.py](https://github.com/silvery107/rl-mpc-locomotion/blob/df944efacdd403c05600907a3866dfe400f6d067/MPC_Controller/FSM_states/ControlFSMData.py) · `ControlFSMData`
- [MPC_Controller/FSM_states/FSM_State.py](https://github.com/silvery107/rl-mpc-locomotion/blob/df944efacdd403c05600907a3866dfe400f6d067/MPC_Controller/FSM_states/FSM_State.py) · `FSM_State`
