# P098 固定源码调用链

源码和 `dm_control 1.0.54` 对应官方提交 `45eab8c8187dcc87cb460cceb336c6da6a363226`。Git 树共列出 `2483` 条路径，审计稀疏检出物化 `160` 条，覆盖许可证、套件入口、cartpole 任务及模型、RL 环境和相关测试。`mujoco/engine.py` 与 `utils/rewards.py` 按同一提交在线核对。安装包与 Git 树中的 `cartpole.py`、`cartpole.xml`、`control.py`、`suite_test.py` 和 `loader_test.py` 的 Git blob 逐一比对，五个文件均相同。 [源码树清单](source_tree.txt) · [稀疏规则](../../repos/P098/.git/info/sparse-checkout) · [固定源码树](https://github.com/google-deepmind/dm_control/tree/45eab8c8187dcc87cb460cceb336c6da6a363226) · [MuJoCo 引擎依赖](../P096/SOURCE_MAP.md)

| 入口 | 输入与输出 | 固定源码 |
| --- | --- | --- |
| `suite.load` 和 `build_environment` | 接受 domain、task 和参数，根据注册表调用对应任务工厂。 | [`dm_control/suite/__init__.py:93`](https://github.com/google-deepmind/dm_control/blob/45eab8c8187dcc87cb460cceb336c6da6a363226/dm_control/suite/__init__.py#L93) |
| `cartpole.balance` | 创建 MuJoCo 物理实例、平衡任务和控制环境。课程将回合时限设为 `0.20 s`。 | [`dm_control/suite/cartpole.py:40`](https://github.com/google-deepmind/dm_control/blob/45eab8c8187dcc87cb460cceb336c6da6a363226/dm_control/suite/cartpole.py#L40) |
| `Balance.initialize_episode` / `get_observation` | 用任务种子采样初始车位、近竖直摆杆和初速度，返回 `position` 与 `velocity`。 | [`dm_control/suite/cartpole.py:177`](https://github.com/google-deepmind/dm_control/blob/45eab8c8187dcc87cb460cceb336c6da6a363226/dm_control/suite/cartpole.py#L177) |
| `Environment.reset` / `step` | 重置返回 `FIRST`。一步先写动作、推进物理子步、读取奖励与观察。到时间上限时返回 `LAST`，折扣为 1。 | [`dm_control/rl/control.py:82`](https://github.com/google-deepmind/dm_control/blob/45eab8c8187dcc87cb460cceb336c6da6a363226/dm_control/rl/control.py#L82) |
| `Physics.step` | `control.Environment` 传入子步数，通过 MuJoCo 绑定更新物理状态与派生值。 | [`dm_control/mujoco/engine.py:164`](https://github.com/google-deepmind/dm_control/blob/45eab8c8187dcc87cb460cceb336c6da6a363226/dm_control/mujoco/engine.py#L164) |
| `Balance._get_reward` | 分别求姿态、车位、动作和角速度容差因子，生成稠密奖励。 | [`dm_control/suite/cartpole.py:204`](https://github.com/google-deepmind/dm_control/blob/45eab8c8187dcc87cb460cceb336c6da6a363226/dm_control/suite/cartpole.py#L204) · [`dm_control/utils/rewards.py:93`](https://github.com/google-deepmind/dm_control/blob/45eab8c8187dcc87cb460cceb336c6da6a363226/dm_control/utils/rewards.py#L93) |
| `SuiteTest.test_environment_is_deterministic` | 相同动作和种子生成两条轨迹，逐步核对步类型、奖励、折扣以及观察数组。 | [`dm_control/suite/suite_test.py:171`](https://github.com/google-deepmind/dm_control/blob/45eab8c8187dcc87cb460cceb336c6da6a363226/dm_control/suite/suite_test.py#L171) |

对于单摆杆平衡任务，稠密奖励写作 $r=((1+\cos\theta)/2)\,C(x)\,U(u)\,V(\dot\theta)$。$C$ 由小车位置容差换算，$U$ 由二次动作容差换算，$V$ 由角速度容差换算。各因子在 `[0,1]` 内，直立、居中、平稳且动作较小时奖励较高。 [奖励实现](https://github.com/google-deepmind/dm_control/blob/45eab8c8187dcc87cb460cceb336c6da6a363226/dm_control/suite/cartpole.py#L204)

课程使用新建环境的固定种子和预先给定的动作序列做重复性检查。当前动作规格由 `action_spec()` 提供，有限值和范围校验放在课程入口，随后才调用真实 `step`。 [课程真实接口](../../labs/P098/control_trial.py) · [契约负例](../../labs/P098/test_contract.py)
