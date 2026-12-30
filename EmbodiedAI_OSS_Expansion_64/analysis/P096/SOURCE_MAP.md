# P096 固定源码调用链

源码工作树和运行发行包锁定 `4.2.0` 的 `de0e1b204e988a2a014e24dcf17883f272fc119c`。Git 树列出 `2553` 条路径，审计稀疏检出物化其中 `160` 条，范围覆盖根说明、教程、公开头文件、碰撞和前向动力学实现、官方 humanoid 模型及原始 rollout 测试。表中 XML 编译器和约束求解的实现另外按同一发布提交在线核对。默认分支 `ecf86b6ba86381ff198e9fd12c91db9da798847e` 作为版本差异参考。 [发布版源码树清单](source_tree.txt) · [稀疏规则](../../repos/P096/.git/info/sparse-checkout) · [4.2.0 发行源码](https://github.com/google-deepmind/mujoco/tree/de0e1b204e988a2a014e24dcf17883f272fc119c) · [主线源码](https://github.com/google-deepmind/mujoco/tree/ecf86b6ba86381ff198e9fd12c91db9da798847e)

| 入口 | 观察重点 | 固定源码 |
| --- | --- | --- |
| `mj_loadXML` | 读取模型 XML 和外部资源，返回编译后的 `mjModel`。应用层以模型创建配套 `mjData`。 | [`sample/basic.cc:114`](https://github.com/google-deepmind/mujoco/blob/de0e1b204e988a2a014e24dcf17883f272fc119c/sample/basic.cc#L114) · [`src/xml/xml_api.cc:40`](https://github.com/google-deepmind/mujoco/blob/de0e1b204e988a2a014e24dcf17883f272fc119c/src/xml/xml_api.cc#L40) |
| `mj_step` | 校验状态、计算前向动力学，并按 `opt.integrator` 选择积分方法。官方 C++ 示例通过同一个入口将状态推进到下一帧。 | [`include/mujoco/mujoco.h:203`](https://github.com/google-deepmind/mujoco/blob/de0e1b204e988a2a014e24dcf17883f272fc119c/include/mujoco/mujoco.h#L203) · [`sample/basic.cc:152`](https://github.com/google-deepmind/mujoco/blob/de0e1b204e988a2a014e24dcf17883f272fc119c/sample/basic.cc#L152) |
| `mj_fwdPosition` | 从广义坐标更新运动学、惯量、碰撞、约束等与位置相关的量。 | [`src/engine/engine_forward.c:68`](https://github.com/google-deepmind/mujoco/blob/de0e1b204e988a2a014e24dcf17883f272fc119c/src/engine/engine_forward.c#L68) |
| `mj_collision` | 生成潜在相交几何体的碰撞信息，把接触位置、距离和局部坐标供给约束处理。 | [`src/engine/engine_collision_driver.c:1016`](https://github.com/google-deepmind/mujoco/blob/de0e1b204e988a2a014e24dcf17883f272fc119c/src/engine/engine_collision_driver.c#L1016) |
| `mj_makeConstraint` | 组织等式约束、关节限制、摩擦和接触相关数据，供动力学求解器构造约束行。 | [`src/engine/engine_core_constraint.c:3878`](https://github.com/google-deepmind/mujoco/blob/de0e1b204e988a2a014e24dcf17883f272fc119c/src/engine/engine_core_constraint.c#L3878) |
| `mj_solNewton` | Newton 是可选约束求解器之一，其解参与系统的加速度和约束力计算。 | [`src/engine/engine_solver.c:6635`](https://github.com/google-deepmind/mujoco/blob/de0e1b204e988a2a014e24dcf17883f272fc119c/src/engine/engine_solver.c#L6635) |
| `mj_Euler` 和 `mj_RungeKutta` | 在同一物理模型上比较两种积分。Euler 在此无阻尼例中用更新后的速度推进位置，RK4 对中间斜率做多次计算。 | [`engine_forward.c:2284`](https://github.com/google-deepmind/mujoco/blob/de0e1b204e988a2a014e24dcf17883f272fc119c/src/engine/engine_forward.c#L2284) · [`engine_forward.c:2332`](https://github.com/google-deepmind/mujoco/blob/de0e1b204e988a2a014e24dcf17883f272fc119c/src/engine/engine_forward.c#L2332) |
| `mj_contactForce` | 从已求解的接触索引读取局部坐标中的力和力矩。本例第一个分量用于检查球与地面间的法向力。 | [`include/mujoco/mujoco.h:663`](https://github.com/google-deepmind/mujoco/blob/de0e1b204e988a2a014e24dcf17883f272fc119c/include/mujoco/mujoco.h#L663) |

动力学关系可写为 $M(q)\dot{v}+c(q,v)=\tau+J^Tf$。$q$ 是广义坐标，$v$ 是广义速度，$M$ 是惯量矩阵，$c$ 包含重力和速度相关项，$\tau$ 是广义力，$J$ 是约束雅可比，$f$ 是求解得到的约束力。自由球在接触前只有重力，接触后法向约束力用于检查实际承托。 [MuJoCo 计算原理](https://mujoco.readthedocs.io/en/stable/computation/index.html)

发行版的原始 `test_one_rollout` 用多种模型对照 `rollout` 和逐步调用的状态结果。标签与主线的这份 `rollout_test.py` 都对应 Git blob `e964ab39a6f384d6cd62d11f567a32db0233ea65`，且与运行包的原始测试字节相同。课程另行比较自由落体解析式、摆杆机械能与两类 XML 导入轨迹。 [发行版原始测试](https://github.com/google-deepmind/mujoco/blob/de0e1b204e988a2a014e24dcf17883f272fc119c/python/mujoco/rollout_test.py#L216) · [本课程代码](../../labs/P096/engine_trial.py)
