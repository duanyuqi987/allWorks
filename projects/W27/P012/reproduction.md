# P012 官方案例复现

官方单机 PID 例无界面推进 192 控制帧、4 秒，终点跟踪误差约 0.09369 m；上游 14 项通过。

使用 Python 3.12 隔离部署，运行上游 pid.py，选择单机、关闭界面与障碍物，保留实际 Logger 数组。该段没有真实飞行或固件操作。

[官方运行命令](../../../runs/W27/P012/20261229T101735Z-official.AEKYvX/argv.sh) · [案例输出](../../../runs/W27/P012/20261229T101735Z-official.AEKYvX/stdout.log) · [课程测试命令](../../../runs/W27/P012/20261229T101859Z-contract.yW8Uqv/argv.sh) · [部署证据](../../../runs/W27/P012/20261229T101412Z-env.zI13N2/stdout.log) · [上游测试](../../../runs/W27/P012/20261229T101735Z-upstream-test.DvhqBj/stdout.log)
