# P028 Human-to-Humanoid 源码分析

仓库将 Unitree H1 的遥操作任务、Privileged Teacher、学生策略和参考动作加载分到 Isaac Gym 环境、RSL-RL 和 PHC 运动库。训练及回放都通过 Hydra 选择配置。[训练入口](https://github.com/LeCAR-Lab/human2humanoid/blob/750f1fa052641f0fde43669d50cb4e407dabe6c8/legged_gym/legged_gym/scripts/train_hydra.py#L26) · [回放入口](https://github.com/LeCAR-Lab/human2humanoid/blob/750f1fa052641f0fde43669d50cb4e407dabe6c8/legged_gym/legged_gym/scripts/play_hydra.py#L46)

- 官方单帧学生的普通观察 90 维，训练另有 167 维特权观察。订单中的 H1 动作维数为 19，actor 与 critic 走两个独立的输入层。actor 的确定性推理直接返回均值。[学生案例](https://github.com/LeCAR-Lab/human2humanoid/blob/750f1fa052641f0fde43669d50cb4e407dabe6c8/README.md#L109) · [动作配置](https://github.com/LeCAR-Lab/human2humanoid/blob/750f1fa052641f0fde43669d50cb4e407dabe6c8/legged_gym/legged_gym/cfg/env/env_teleop.yaml#L33) · [策略网络](https://github.com/LeCAR-Lab/human2humanoid/blob/750f1fa052641f0fde43669d50cb4e407dabe6c8/rsl_rl/rsl_rl/modules/actor_critic.py#L37)
- PPO 学习从轨迹缓冲计算 GAE。终止后不会用下一状态价值补上本轮回报。上游可选 DAgger 权重退火，改变 PPO 和模仿项的占比。[轨迹回报](https://github.com/LeCAR-Lab/human2humanoid/blob/750f1fa052641f0fde43669d50cb4e407dabe6c8/rsl_rl/rsl_rl/storage/rollout_storage.py#L131) · [蒸馏权重](https://github.com/LeCAR-Lab/human2humanoid/blob/750f1fa052641f0fde43669d50cb4e407dabe6c8/rsl_rl/rsl_rl/algorithms/ppo.py#L145)
- 锁定版学习子模块没有独立的遥操作测试套件。课程调用该版 ActorCritic 和 RolloutStorage 的真实实现，检查两种观察维数、错误输入和回合末尾断开。
