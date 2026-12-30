# P018 源码学习记录

上游提交 c2ff1f113b711af15cf85e6fcec1de00c304a6e4。

- 按任务名解出配置，选择 CPU 设备及模拟后端后构造环境。 [mujoco_playground/_src/rl/env_registry.py:45](https://github.com/google-deepmind/mujoco_playground/blob/c2ff1f113b711af15cf85e6fcec1de00c304a6e4/mujoco_playground/_src/rl/env_registry.py#L45)

- SO101 场景配置把控制和奖励加入仿真，任务规格决定动作与观察。 [mujoco_playground/tasks/manipulation/pick_cube/so101/task.py:189](https://github.com/google-deepmind/mujoco_playground/blob/c2ff1f113b711af15cf85e6fcec1de00c304a6e4/mujoco_playground/tasks/manipulation/pick_cube/so101/task.py#L189)

- 物理子步与控制周期有不同语义，奖励保留总值和分项。 [third_party/reaf_sim/reaf/simulation/torch/_src/builders/config.py:25](https://github.com/google-deepmind/mujoco_playground/blob/c2ff1f113b711af15cf85e6fcec1de00c304a6e4/third_party/reaf_sim/reaf/simulation/torch/_src/builders/config.py#L25)
