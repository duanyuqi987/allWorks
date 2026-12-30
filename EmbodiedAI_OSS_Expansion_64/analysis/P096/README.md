# P096 MuJoCo 物理引擎

W49 对应原始记录 A01。MuJoCo 为具身仿真提供刚体运动、碰撞、接触约束、积分和传感器输出。它在引擎层读入模型与控制量，生成位置、速度、接触力与时间。P098 `dm_control` 在同类运行时之上定义任务和奖励，原课程 P019 提供模型集合，P018 提供机器人任务与学习环境。 [项目索引](../../inventory/project_index.csv) · [上游仓库](https://github.com/google-deepmind/mujoco) · [官方文档](https://mujoco.readthedocs.io/en/stable/programming/simulation.html)

本例按自由落体、摆杆能量和模型导入依次学习。第一步用无接触解析轨迹确认时步与尺寸，第二步用地面实际法向力确认碰撞，第三步比较 Euler 和 RK4 的能量误差，最后把等价铰链用 MJCF 和 URDF 分别载入测试。模型都是合成的单刚体和单铰链。 [实验入口](../../labs/P096/README.md) · [实测与复跑](EXPERIMENT.md)

源码把编译后的模型常量与每步状态分开。`mjModel` 集中保存结构、质量和积分参数，`mjData` 保存随时间变化的坐标、速度、约束和工作区。读取状态时要留意 `mj_step` 与 `mj_forward` 的顺序，保证传感器和接触量与导出的采样时刻一致。 [源码地图](SOURCE_MAP.md) · [环境](ENV.md) · [许可](LICENSE_REVIEW.md)
