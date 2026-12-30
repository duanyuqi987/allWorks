# P022 Humanoid-Gym 官方 XBot-L CPU 仿真

使用独立 Python 3.10、PyTorch 2.3.1+cpu、上游固定的 MuJoCo 2.3.6 和 NumPy 1.23.5。官方 2.3.6 可加载带 `sensornoise` 的原 MJCF，首轮 3.1.6 按原样读取时拒绝了该标志。环境依赖将 PyTorch CPU index 和其他 PyPI 软件包分开解析。仓库中的 `policy_example.pt` 是实文件，记录其摘要以及模型网格摘要。代码许可见 BSD-3-Clause 声明，模型随锁定仓库提供，本轮只在本地执行。[官方案例与权重](https://github.com/roboterax/humanoid-gym/blob/ae46e201c85a2b17e7f2cea59a441dae7ea88a8f/README.md#L100) · [依赖](https://github.com/roboterax/humanoid-gym/blob/ae46e201c85a2b17e7f2cea59a441dae7ea88a8f/setup.py#L42) · [许可](https://github.com/roboterax/humanoid-gym/blob/ae46e201c85a2b17e7f2cea59a441dae7ea88a8f/humanoid/envs/base/LICENSE)

CPU 入口从原文件加载 XBotLCfg，隔离了 `humanoid.envs` 导入时附带的 Isaac Gym 训练注册，将预览替换为指标采集，默认平地回放限制在 2000 步。其余持续使用上游原脚本、权重及模型资产。

```bash
cd /media/ps/lanyuebot/ThirdWorks/allWorks
bash tools/run-check.sh W15 P022 env 150 -- bash "$PWD/projects/W15/P022/env.sh"
bash tools/run-check.sh W15 P022 official 90 -- unshare --user --map-root-user --net --kill-child bash "$PWD/projects/W15/P022/run.sh"
bash tools/run-check.sh W15 P022 contract 90 -- unshare --user --map-root-user --net --kill-child bash "$PWD/projects/W15/P022/run.sh" --contract
```

2.0 s 内推进 2000 步，另有初始化 1 ms。200 次策略更新均收到 705 维观察并返回 12 维动作。初始前向指令 0.4 m/s，机身前向跟踪 RMSE 0.20532 m/s，世界 X 位移 0.50431 m，基座高度 0.85890–0.89617 m，峰值指令力矩 121.171 N·m。独立复跑轨迹逐字节一致，2 项课程断言通过。该结果覆盖短程平地仿真，地形泛化和恢复能力另需验证。

[固定环境](../../../runs/W15/P022/20261230T013817Z-env.V8Lzco/pip-freeze.txt) · [旧引擎失败](../../../runs/W15/P022/20261230T013753Z-official.KAV1u4/stderr.log) · [官方路径指标](../../../runs/W15/P022/20261230T013929Z-official.I0afoA/metrics.json) · [独立复跑](../../../runs/W15/P022/20261230T013931Z-official.vPvBIG/metrics.json) · [课程断言](../../../runs/W15/P022/20261230T013933Z-contract.N8bCae/stderr.log)
