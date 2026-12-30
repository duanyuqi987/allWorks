# W16 P024 LocoMuJoCo 源码分析

固定提交 `663605c5e1ac1a2cf1b6c05e331ac262e41718fb`。本次跟读上游快速开始中 UnitreeH1 的 `squat` 模仿数据回放。仓库源码使用 MIT 许可证。[已固定的上游源码](https://github.com/robfiras/loco-mujoco/tree/663605c5e1ac1a2cf1b6c05e331ac262e41718fb)

| 入口 | 调用与数据边界 |
| --- | --- |
| `loco_mujoco/task_factories/imitation_factory.py:44,130` | `ImitationFactory.make()` 从注册表选择环境并解析 `DefaultDatasetConf`。`get_default_traj()` 把 `mocap/UnitreeH1/squat` 载入轨迹容器，再对齐到仿真控制周期。工厂返回环境及轨迹。 [初始化与数据导入](https://github.com/robfiras/loco-mujoco/blob/663605c5e1ac1a2cf1b6c05e331ac262e41718fb/loco_mujoco/task_factories/imitation_factory.py#L44) |
| `loco_mujoco/environments/humanoids/unitreeH1.py:14` | CPU `UnitreeH1` 环境用 H1 MJCF。模型有自由基座和 19 个执行器。配置的 49 维基础观察省略基座水平位置，19 维动作默认重缩放到电机范围。 [模型与观测定义](https://github.com/robfiras/loco-mujoco/blob/663605c5e1ac1a2cf1b6c05e331ac262e41718fb/loco_mujoco/environments/humanoids/unitreeH1.py#L14) |
| `loco_mujoco/environments/base.py:524,639` 与 `loco_mujoco/datasets/data_generation/utils.py:61,121` | `play_trajectory()` 重置轨迹游标并逐帧调用 `ExtendTrajData`。记录器将参考姿态写入 MuJoCo 状态，执行 `mj_forward` 更新位置与运动学量，推进轨迹并存储读数。 [回放环路](https://github.com/robfiras/loco-mujoco/blob/663605c5e1ac1a2cf1b6c05e331ac262e41718fb/loco_mujoco/environments/base.py#L524) [记录器](https://github.com/robfiras/loco-mujoco/blob/663605c5e1ac1a2cf1b6c05e331ac262e41718fb/loco_mujoco/datasets/data_generation/utils.py#L121) |
| `loco_mujoco/core/trajectory/handler.py:115,531` | `split_points` 给出有效轨迹边界。100000 个存储行是上游为 JIT 形状稳定预留的补齐容量。`RandomStartTrajectoryHandler.sample_start()` 在 NumPy 后端从全局随机源选择轨迹和起点，故 CPU 验证固定 NumPy 种子。 [轨迹索引与随机起点](https://github.com/robfiras/loco-mujoco/blob/663605c5e1ac1a2cf1b6c05e331ac262e41718fb/loco_mujoco/core/trajectory/handler.py#L531) |

原始动作 → 工厂组装 H1 与参考 → 轨迹游标 → 参考状态写入 `MjData` → `mj_forward` → 记录姿态。该案例验证运动学回放。闭环模仿效果还需要已训练策略经 `step` 驱动物理模型的独立证据。
