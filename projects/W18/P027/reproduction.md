# P027 ASAP 官方 G1 CPU Sim2Sim

工作站使用系统 ROS 2 Humble、独立 Python 3.10、MuJoCo 3.13.0 和 ONNX Runtime 1.23.2 CPU。Unitree Python SDK 固定到官方提交 `814556d15970dd2ecf1c9984e845ca02ab07e206`。直接打包安装会漏掉 SDK 原目录的 AMD64 库，当前以可编辑路径加载锁定源码及其厂商库。软件许可证 MIT，发布策略按官方档案在本地研究使用。[官方仿真](https://github.com/LeCAR-Lab/ASAP/blob/df5320cc47dd8cad97961bdfabfe402dd62ad999/README.md#L501) · [ASAP 许可](https://github.com/LeCAR-Lab/ASAP/blob/df5320cc47dd8cad97961bdfabfe402dd62ad999/LICENSE) · [SDK 源码](https://github.com/unitreerobotics/unitree_sdk2_python/tree/814556d15970dd2ecf1c9984e845ca02ab07e206)

用固定步数调度上游仿真和步态类，初始姿态采用 G1 默认关节角，解除仿真弹力带。将 ROS 仿真时钟供给步态相位。DDS 的 `rt/lowstate` 与 `rt/lowcmd` 都在独立网络命名空间里只经 `lo` 往返，上游命令映射和扭矩限幅照常执行。

```bash
cd /media/ps/lanyuebot/ThirdWorks/allWorks
bash tools/run-check.sh W18 P027 env 300 -- bash "$PWD/projects/W18/P027/env.sh"
bash tools/run-check.sh W18 P027 official 125 -- unshare --user --map-root-user --net --kill-child bash "$PWD/projects/W18/P027/run.sh"
bash tools/run-check.sh W18 P027 contract 120 -- unshare --user --map-root-user --net --kill-child bash "$PWD/projects/W18/P027/run.sh" --contract
```

两次 400 步物理运行各推进 2.0 s，分别完成 100 轮状态与 29 维关节命令往返。ONNX 输入 500，输出 12。前向指令 0.15 m/s 时，世界坐标 X 净移分别为 0.09827 m 和 0.10386 m。观测到的基座最低高度为 0.72953 m。独立 40 步测试确认无状态时 SDK 命令对象无变化，有状态时往返 10 轮。DDS 异步调度下两次轨迹存在数值差异。当前结果覆盖短程步态闭环与输入门控，持续速度跟踪及切换到模仿任务仍有待验证。

[环境](../../../runs/W18/P027/20261230T015740Z-env.ItL0uf/pip-freeze.txt) · [原 SDK 打包问题](../../../runs/W18/P027/20261230T015639Z-official.uiYtMi/stderr.log) · [原模型摘要](../../../runs/W18/P027/20261230T015841Z-official.Zi8ubl/inputs.sha256) · [第一次仿真](../../../runs/W18/P027/20261230T015841Z-official.Zi8ubl/metrics.json) · [独立复跑](../../../runs/W18/P027/20261230T015844Z-official.xkzNNp/metrics.json) · [课程自动化](../../../runs/W18/P027/20261230T015847Z-contract.rXu0AQ/metrics.json)
