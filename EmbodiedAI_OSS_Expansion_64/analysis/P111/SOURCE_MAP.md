# P111 Gymnasium-Robotics 源码分析

固定提交 `88c1c3704d46e691f352af35b3d1d7f6deb1a822`。课程在 P018 的 MuJoCo Core 身上使用公开发行的 `gymnasium-robotics 1.4.3` 和 `pettingzoo 1.28.0`，依赖包安装到 P111 单独的覆盖层。 [环境证据](../../runs/W52/P111/20261230T070316Z-env.opzDQ2/stdout.log)

`FetchReach-v4` 通过环境注册器进入 `MujocoFetchReachEnv`。四维动作为末端三轴控制和夹爪输入，环境返回本体观察、已达目标和期望目标。奖励由目标几何距离决定，时间上限由外层 `TimeLimit` 单独标记。 [环境源码](https://github.com/Farama-Foundation/Gymnasium-Robotics/blob/88c1c3704d46e691f352af35b3d1d7f6deb1a822/gymnasium_robotics/envs/fetch/reach.py) · [通用 Fetch 入口](https://github.com/Farama-Foundation/Gymnasium-Robotics/blob/88c1c3704d46e691f352af35b3d1d7f6deb1a822/gymnasium_robotics/envs/fetch/fetch_env.py)
