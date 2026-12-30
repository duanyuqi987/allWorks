# P020 Legged Gym 环境与复现

本机 Ubuntu 22.04.5。课程 CPU 对照使用独立 Python 3.10、PyTorch 2.3.1+cpu 与 NumPy 1.26.4。仓库声明 BSD-3-Clause，仿真运行时来自 NVIDIA 独立发行。官方训练、官方零动作测试均在第 35 行 `import isaacgym` 退出 1。本轮执行到了入口导入阶段，未获得物理环境、策略训练或回报数据。NVIDIA 当前公开归档提供 Preview 4，并要求接受独立许可，Preview 3 已从公开归档下架。[官方入口](https://github.com/leggedrobotics/legged_gym/blob/8fa29acc6fd1910c3d9659eef6310bdd301cde0a/README.md#L29) · [NVIDIA 下载归档](https://developer.nvidia.com/isaac-gym/download) · [NVIDIA Preview 3 状态](https://forums.developer.nvidia.com/t/isaac-gym-preview-3-for-linux/345516)

```bash
cd /media/ps/lanyuebot/ThirdWorks/allWorks
repo="$PWD/upstream/W14/P020"
python="$PWD/envs/P020/cpu-contract/bin/python"
bash tools/run-check.sh W14 P020 official 60 -- env PYTHONPATH="$repo" "$python" "$repo/legged_gym/scripts/train.py" --task=anymal_c_flat --sim_device=cpu --rl_device=cpu --headless --num_envs=4 --max_iterations=1 --seed=42
bash tools/run-check.sh W14 P020 upstream-test 60 -- env PYTHONPATH="$repo" "$python" "$repo/legged_gym/tests/test_env.py" --task=anymal_c_flat --sim_device=cpu --rl_device=cpu --headless --num_envs=4 --seed=42
bash tools/run-check.sh W14 P020 contract 50 -- "$python" "$PWD/projects/W14/P020/verify_reward.py"
```

CPU 单元对照 3 项通过。零速度误差奖励为 1，平面误差 1 m/s 时为 0.01831564。扭矩与动作变化分别得到平方和 9、4。超时截断时原终止函数不触发终止惩罚。恢复官方案例先使用已获许可的 Isaac Gym 运行时和适配的 Python 3.8、RSL-RL v1.0.2。先保留 CPU 物理路径，再核对 Preview 4 与锁定代码的接口差异。

[环境冻结](../../../runs/W14/P020/20261230T013224Z-env.qixGEp/pip-freeze.txt) · [官方训练失败](../../../runs/W14/P020/20261230T013258Z-official.wM3LZf/stderr.log) · [上游测试失败](../../../runs/W14/P020/20261230T013258Z-upstream-test.kWPUEd/stderr.log) · [课程断言](../../../runs/W14/P020/20261230T013259Z-contract.mmucwL/stderr.log)
