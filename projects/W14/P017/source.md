# P017 Isaac Lab 源码导读

## 官方案例使用的版本

上游 `v2.3.1` 的提交为 `5c2ec81cb17532d32f7922dd7fcaae40d123b71a`。发布说明列出 Isaac Sim 4.5、5.0、5.1 的兼容范围，本轮使用本机的 Isaac Sim 4.5 和 PhysX。独立 Git 工作树检出 1,033 个路径，Git 树共 1,817 个记录，覆盖任务、训练入口、配置、无头启动、所选测试及源码依赖。 [发行版兼容表](https://github.com/isaac-sim/IsaacLab/blob/5c2ec81cb17532d32f7922dd7fcaae40d123b71a/README.md#L51) · [发行版 Git 锁](checkout.json)

1. `train.py` 的 `AppLauncher` 启动无头 Kit，`hydra_task_config` 解析任务配置和代理配置。命令行指定设备、两个环境、种子 42 和一轮 PPO。 [训练入口](https://github.com/isaac-sim/IsaacLab/blob/5c2ec81cb17532d32f7922dd7fcaae40d123b71a/scripts/reinforcement_learning/rsl_rl/train.py#L108)
2. `Isaac-Cartpole-v0` 绑定 `ManagerBasedRLEnv`、`CartpoleEnvCfg` 和 RSL-RL 代理配置。场景从官方 USD 组装关节、地面及各实例。策略接收两个关节的相对位置和速度，一维动作由 `JointEffortActionCfg` 映射到滑轨关节。 [Gymnasium 任务注册](https://github.com/isaac-sim/IsaacLab/blob/5c2ec81cb17532d32f7922dd7fcaae40d123b71a/source/isaaclab_tasks/isaaclab_tasks/manager_based/classic/cartpole/__init__.py#L18) · [任务配置](https://github.com/isaac-sim/IsaacLab/blob/5c2ec81cb17532d32f7922dd7fcaae40d123b71a/source/isaaclab_tasks/isaaclab_tasks/manager_based/classic/cartpole/cartpole_env_cfg.py#L34) · [官方机器人资产配置](https://github.com/isaac-sim/IsaacLab/blob/5c2ec81cb17532d32f7922dd7fcaae40d123b71a/source/isaaclab_assets/isaaclab_assets/robots/cartpole.py#L18)
3. `ManagerBasedRLEnv.step` 在每个策略步执行两次物理积分，随后计算终止和奖励，重置已完成的环境并返回新观测。训练入口通过 `RslRlVecEnvWrapper` 为 `OnPolicyRunner` 组装张量字典、完成标志和时限信息。代理配置每个环境采样 16 步，两环境合计 32 步。 [环境步进](https://github.com/isaac-sim/IsaacLab/blob/5c2ec81cb17532d32f7922dd7fcaae40d123b71a/source/isaaclab/isaaclab/envs/manager_based_rl_env.py#L154) · [向量环境包装](https://github.com/isaac-sim/IsaacLab/blob/5c2ec81cb17532d32f7922dd7fcaae40d123b71a/source/isaaclab_rl/isaaclab_rl/rsl_rl/vecenv_wrapper.py#L144) · [PPO 采样配置](https://github.com/isaac-sim/IsaacLab/blob/5c2ec81cb17532d32f7922dd7fcaae40d123b71a/source/isaaclab_tasks/isaaclab_tasks/manager_based/classic/cartpole/agents/rsl_rl_ppo_cfg.py#L14)
4. RSL-RL 原生入口生成检查点。项目脚本用同一任务和代理配置加载它，读取实际物理关节状态与 GPU 动力学设置。选取的上游原始测试覆盖仿真单例、初始化和时间步、版本、Kit 设置、无头模式、零重力。 [正式训练与关闭入口](https://github.com/isaac-sim/IsaacLab/blob/5c2ec81cb17532d32f7922dd7fcaae40d123b71a/scripts/reinforcement_learning/rsl_rl/train.py#L184) · [上游原始测试](https://github.com/isaac-sim/IsaacLab/blob/5c2ec81cb17532d32f7922dd7fcaae40d123b71a/source/isaaclab/test/sim/test_simulation_context.py#L37) · [本项目回放](checkpoint_replay.py)

课程离线示例用于练习 PPO 概率比和截断目标。此次正式用例另外覆盖 USD 模型加载、GPU 仿真、并行采样、策略更新和检查点重放。 [课程项目说明](../../../inputs/EmbodiedAI_95_Labs_48Weeks/weeks/W14/P017_isaaclab/README.md)

## 原固定默认分支

`9ac1da9d12192428ccf6f27a22f057e5aa812655` 是 3.1.0 的默认分支源码快照。该提交声明 Python 3.12 和 Isaac Sim 6.3，并在 Newton 可选配置中引用独立固定的 Newton Git 提交与 Warp 版本。 [默认分支 Git 锁](checkout-initial.json) · [默认分支兼容表](https://github.com/isaac-sim/IsaacLab/blob/9ac1da9d12192428ccf6f27a22f057e5aa812655/README.md#L66) · [依赖配置](https://github.com/isaac-sim/IsaacLab/blob/9ac1da9d12192428ccf6f27a22f057e5aa812655/pyproject.toml#L19)

统一脚本交由后端入口解析训练任务与运行器。默认分支的原生 Cartpole 确定性测试在两个环境上比较固定动作下的观察与奖励，仍待按该提交的运行时复验。 [默认分支训练分发](https://github.com/isaac-sim/IsaacLab/blob/9ac1da9d12192428ccf6f27a22f057e5aa812655/scripts/reinforcement_learning/train.py#L11) · [默认分支原生确定性测试](https://github.com/isaac-sim/IsaacLab/blob/9ac1da9d12192428ccf6f27a22f057e5aa812655/source/isaaclab_tasks/test/core/test_environment_determinism.py#L25)

## 许可

本轮读取的 Isaac Lab 主代码使用 BSD 3-Clause。Isaac Sim 二进制和 NVIDIA 官方 USD 依发行文档的独立条款核对，运行时与模型留在本地环境目录。 [Isaac Lab 许可](https://github.com/isaac-sim/IsaacLab/blob/5c2ec81cb17532d32f7922dd7fcaae40d123b71a/LICENSE) · [Isaac Sim 许可文件](https://github.com/isaac-sim/IsaacLab/blob/5c2ec81cb17532d32f7922dd7fcaae40d123b71a/docs/licenses/dependencies/isaacsim-license.txt)
