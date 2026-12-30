# P108 源码路径

固定分析提交为 `5ce6643f3092639d08f7b0f90ed1c6a84f50552c`。正式复跑使用 v1.5.0，差异包括任务构造参数和 MuJoCo 版本要求。

| 路径 | 观察点 |
| --- | --- |
| [环境注册与创建](https://github.com/ARISE-Initiative/robosuite/blob/5ce6643f3092639d08f7b0f90ed1c6a84f50552c/robosuite/environments/base.py#L19-L56) | 环境类由元类注册，`make` 用字符串名称定位环境类。 |
| [`MujocoEnv.step`](https://github.com/ARISE-Initiative/robosuite/blob/5ce6643f3092639d08f7b0f90ed1c6a84f50552c/robosuite/environments/base.py#L467-L548) | 每个控制周期执行多个物理子步，串接动作应用、MuJoCo 步进、观测更新和奖励计算。 |
| [`FixedBaseRobot.control`](https://github.com/ARISE-Initiative/robosuite/blob/5ce6643f3092639d08f7b0f90ed1c6a84f50552c/robosuite/robots/fixed_base_robot.py#L121-L178) | 将策略动作交给各部件控制器，按照执行器分配和上下限写入仿真控制量。 |
| [`PickPlace` 场景搭建](https://github.com/ARISE-Initiative/robosuite/blob/5ce6643f3092639d08f7b0f90ed1c6a84f50552c/robosuite/environments/manipulation/pick_place.py#L520-L690) | 将机械臂、料箱、物体和采样器组合进任务模型并定义观测。 |
| [放置成功判定](https://github.com/ARISE-Initiative/robosuite/blob/5ce6643f3092639d08f7b0f90ed1c6a84f50552c/robosuite/environments/manipulation/pick_place.py#L737-L767) 和 [`PickPlaceCan`](https://github.com/ARISE-Initiative/robosuite/blob/5ce6643f3092639d08f7b0f90ed1c6a84f50552c/robosuite/environments/manipulation/pick_place.py#L840-L848) | 罐体任务设为单物体模式。成功判定同时检查物体在目标料箱内且末端已离开。 |
| [上游状态回放](https://github.com/ARISE-Initiative/robosuite/blob/5ce6643f3092639d08f7b0f90ed1c6a84f50552c/tests/test_environments/test_action_playback.py#L17-L71) | 恢复任务 XML 和初始状态，以相同动作对照 100 步的扁平仿真状态。 |

固定树中 `pick_place.py` 通过公开源码补读，Git blob 核对为 `6b3e353ea5868a0c6e801c0cb7314419025a5838`。课程运行实际使用 [v1.5.0 的 `PickPlaceCan`](https://github.com/ARISE-Initiative/robosuite/blob/1a8701b90c07c6595ace4af9935d7c5ebe1baed3/robosuite/environments/manipulation/pick_place.py#L829-L837) 和 [其 `MujocoEnv.step`](https://github.com/ARISE-Initiative/robosuite/blob/1a8701b90c07c6595ace4af9935d7c5ebe1baed3/robosuite/environments/base.py#L416-L495)。旧版 `PickPlace` 构造函数未暴露 `seed`，课程以独立随机数生成器固定动作，再保存实测初态用于复播。

[稀疏检出及静态解析范围](SOURCE_INDEX.md) · [运行实现](../../labs/P108/runtime.py)
