# P104 Drake 单摆实验

课程模型采用一根无质量杆及末端质点。最低点为零角度，角度单位为弧度，力矩单位为 N·m，能量单位为 J。L0 用半隐式欧拉推进，比较相同 2 秒时窗内的机械能偏差。运行 L0 只需 Python 标准库。

```bash
cd /media/ps/lanyuebot/ThirdWorks/allWorks/EmbodiedAI_OSS_Expansion_64/labs/P104
PYTHONDONTWRITEBYTECODE=1 /usr/bin/python3 demo.py
PYTHONDONTWRITEBYTECODE=1 /usr/bin/python3 -m unittest -v
```

L1 通过真实 `PendulumPlant`、`Simulator`、`AutoDiffXd` 与 OSQP 检查 1 秒状态、解析梯度和力矩上限。下列命令使用项目缓存中的 wheel 安装本项目环境。需要重新取包时用 `bash setup.sh --fetch`。

```bash
bash setup.sh
env -u PYTHONPATH -u PYTHONHOME PYTHONNOUSERSITE=1 PYTHONDONTWRITEBYTECODE=1 \
  unshare --user --map-root-user --net --kill-child \
  ../../envs/P104/venv/bin/python -m optional_upstream.sdk_demo
```

模型用合成输入与初始状态，运行无需窗口、模型资产、ROS、GPU 或外接设备。执行证据和适用边界见 [项目实验](../../analysis/P104/EXPERIMENT.md)。
