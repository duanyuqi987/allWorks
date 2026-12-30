# P131 RSL-RL 源码分析

完整浅检出 `026172b0812488f79a937e567e883195624e36ff`，包版本 `6.1.0`，源码标记 BSD-3-Clause。RSL-RL 提供策略与学习循环。环境由实现 `VecEnv` 的调用方提供，本次用上游自带的 4 环境测试夹具。 [项目许可证](https://github.com/leggedrobotics/rsl_rl/blob/026172b0812488f79a937e567e883195624e36ff/LICENSE)

| 入口 | 数据和验证 |
| --- | --- |
| `OnPolicyRunner.learn` | 从环境读取 `TensorDict`，形成固定长度 rollout，步进环境后把奖励与结束状态传给算法，随后更新参数。 [源码](https://github.com/leggedrobotics/rsl_rl/blob/026172b0812488f79a937e567e883195624e36ff/rsl_rl/runners/on_policy_runner.py#L58) |
| `PPO.act` 和 `process_env_step` | 动作、价值估计和旧策略概率进入缓冲区。结束与超时分开处理，以便计算带终止语义的回报。 [源码](https://github.com/leggedrobotics/rsl_rl/blob/026172b0812488f79a937e567e883195624e36ff/rsl_rl/algorithms/ppo.py#L146) |
| `PPO.compute_returns` 和 `update` | 先按轨迹回传回报与优势，再按小批量更新 actor、critic 与分布。 [源码](https://github.com/leggedrobotics/rsl_rl/blob/026172b0812488f79a937e567e883195624e36ff/rsl_rl/algorithms/ppo.py#L190) |
| `TestLearnLoop` | 原版 CPU 夹具验证更新参数、迭代计数、回调及多类策略网络。 [上游测试](https://github.com/leggedrobotics/rsl_rl/blob/026172b0812488f79a937e567e883195624e36ff/tests/runners/test_on_policy_runner.py) |
