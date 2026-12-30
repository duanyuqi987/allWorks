# P012 源码学习记录

上游提交 d647e1b67d7504efd186896ecce9e99574dbd916。

- 入口建立 CtrlAviary 和控制器，逐步执行当前指令并保存位置、姿态和控制参考。 [gym_pybullet_drones/examples/pid.py:49](https://github.com/learnsyslab/gym-pybullet-drones/blob/d647e1b67d7504efd186896ecce9e99574dbd916/gym_pybullet_drones/examples/pid.py#L49)

- 动作经四转子的 RPM 传入物理后端，状态更新按控制频率发布。 [gym_pybullet_drones/envs/CtrlAviary.py:7](https://github.com/learnsyslab/gym-pybullet-drones/blob/d647e1b67d7504efd186896ecce9e99574dbd916/gym_pybullet_drones/envs/CtrlAviary.py#L7)

- 官方日志保存时间、状态和控制数组，课程检查帧数与物理量有限性。 [gym_pybullet_drones/utils/Logger.py:123](https://github.com/learnsyslab/gym-pybullet-drones/blob/d647e1b67d7504efd186896ecce9e99574dbd916/gym_pybullet_drones/utils/Logger.py#L123)
