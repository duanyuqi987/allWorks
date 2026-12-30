# P021 Unitree RL Gym 官方 G1 CPU 仿真

使用隔离 Python 3.10、PyTorch 2.3.1+cpu、MuJoCo 3.1.6、NumPy 1.26.4。来源为本仓库跟踪的 `g1.yaml`、`g1_description` 及 `deploy/pre_train/g1/motion.pt`。代码许可为 BSD-3-Clause，模型随锁定仓库提供。权重和完整轨迹仅留课程目录。运行器用记录器代替交互式窗口并将模型映射到 CPU，主脚本的观测构造、原始 TorchScript、PD 和物理步均保留。官方工作流另含 GPU 训练和硬件部署，当前验收范围是 G1 Sim2Sim。[官方复现](https://github.com/unitreerobotics/unitree_rl_gym/blob/276801e46c5d433564f24658bac64f254b7d2d4b/README.md#L104) · [许可](https://github.com/unitreerobotics/unitree_rl_gym/blob/276801e46c5d433564f24658bac64f254b7d2d4b/LICENSE)

```bash
cd /media/ps/lanyuebot/ThirdWorks/allWorks
bash tools/run-check.sh W15 P021 env 180 -- bash "$PWD/projects/W15/P021/env.sh"
bash tools/run-check.sh W15 P021 official 90 -- unshare --user --map-root-user --net --kill-child bash "$PWD/projects/W15/P021/run.sh"
bash tools/run-check.sh W15 P021 contract 90 -- unshare --user --map-root-user --net --kill-child bash "$PWD/projects/W15/P021/run.sh" --contract
```

观测 47 维，动作 12 维，物理推进 1000 步共 2.0 s，策略更新 100 次。初始前向速度指令为 0.5 m/s，运行期间机身前向速度跟踪 RMSE 0.16063 m/s，世界坐标 X 向净位移 0.80383 m，基座高度范围 0.76389–0.79296 m。两次独立回放轨迹文件逐字节一致。2 项课程断言通过。首轮断言将 TorchScript 的形状异常误判为 Python RuntimeError，复跑明确捕获 `torch.jit.Error` 并检查期望 47、实得 46。

[环境冻结](../../../runs/W15/P021/20261230T013406Z-env.Rc68Sd/pip-freeze.txt) · [官方指标](../../../runs/W15/P021/20261230T013449Z-official.BY2EdL/metrics.json) · [独立复跑](../../../runs/W15/P021/20261230T013515Z-official.BqbcQR/metrics.json) · [资产摘要](../../../runs/W15/P021/20261230T013449Z-official.BY2EdL/inputs.sha256) · [课程测试](../../../runs/W15/P021/20261230T013529Z-contract.HEeaG6/stderr.log)
