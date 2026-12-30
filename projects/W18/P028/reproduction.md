# P028 H2O 单环境检查与 CPU 部件测试

主机 Ubuntu 22.04.5，隔离 CPU 部件环境使用 Python 3.10、PyTorch 2.3.1+cpu、NumPy 1.26.4。主仓库为 CC BY-NC 4.0，继承 RSL-RL 等上游声明。官方环境需要 Isaac Gym Preview 4 与相匹配的动作及策略资产，本机 CPU 调用自带的 H1 学生回放入口后，在 Isaac Gym 导入处退出 1。当前有 CPU 部件断言，官方遥操作仿真待运行时与适用的参考动作和已训练学生策略。[安装依赖](https://github.com/LeCAR-Lab/human2humanoid/blob/750f1fa052641f0fde43669d50cb4e407dabe6c8/README.md#L29) · [官方回放](https://github.com/LeCAR-Lab/human2humanoid/blob/750f1fa052641f0fde43669d50cb4e407dabe6c8/README.md#L109) · [NVIDIA 下载与许可](https://developer.nvidia.com/isaac-gym/download)

```bash
cd /media/ps/lanyuebot/ThirdWorks/allWorks
repo="$PWD/upstream/W18/P028"
python="$PWD/envs/P028/cpu-contract/bin/python"
bash tools/run-check.sh W18 P028 official 90 -- env PYTHONPATH="$repo/legged_gym:$repo/rsl_rl:$repo/phc" "$python" "$repo/legged_gym/legged_gym/scripts/play_hydra.py" --config-name=config_teleop task=h1:teleop env.num_observations=90 env.num_privileged_obs=167 env.add_short_history=False num_envs=1 headless=True sim_device=cpu rl_device=cpu
bash tools/run-check.sh W18 P028 contract 75 -- env PYTHONPATH="$repo/rsl_rl" "$python" "$PWD/projects/W18/P028/verify_policy.py"
```

CPU 自动化 2 项通过。90 维普通观察给两个样本各产生 19 维动作，167 维特权观察给两个样本各产生 1 个价值。故意删掉一项观察后形状错误被捕获。两个合成回合的时间边界得到回报矩阵 `[[3.5,4.0],[1.0,7.0]]`。此测试使用随机初始化的实际网络类和固定种子 42。

[环境冻结](../../../runs/W18/P028/20261230T015908Z-env.92W3Lp/pip-freeze.txt) · [官方失败日志](../../../runs/W18/P028/20261230T015922Z-official.0IrINy/stderr.log) · [课程测试](../../../runs/W18/P028/20261230T015922Z-contract.Rn6wtg/stderr.log)
