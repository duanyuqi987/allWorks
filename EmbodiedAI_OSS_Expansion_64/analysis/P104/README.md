# P104 Drake

原记录 A09，归入 W51。`RobotLocomotion/drake` 的数字仓库 ID 为 `16256144`，公开源码在 `master`。本章沿单摆例子阅读系统框架、多体动力学与轨迹优化，源码定位使用公开提交 `778ac9e2147ae4b9053db8489196f9d38cd5d9ad`。源码与运行时固定在适配 Ubuntu 22.04 的 `v1.51.1`。Git 树追踪 5,520 个条目，实际稀疏检出 160 个文件。 [固定源码](https://github.com/RobotLocomotion/drake/tree/778ac9e2147ae4b9053db8489196f9d38cd5d9ad) · [发行说明](https://drake.mit.edu/release_notes/v1.51.1.html)

Drake 将系统拓扑放在 `Diagram`，将状态、参数和固定端口值放在 `Context`，将积分和事件处理放在 `Simulator`。这一接口适合对少量机器人模型展开动力学、约束、灵敏度和优化对照。MuJoCo、Bullet 可以对照固定时步和接触行为，模型姿态单位与接触参数需先对齐。 [官方 Python API](https://drake.mit.edu/pydrake/)

单摆取最低点为零角度，状态向量为 `[θ, θ̇]`，输入力矩为 `τ`，满足 `ml²θ̈ + bθ̇ + mgl sin θ = τ`。`m` 是质点质量，`l` 是到转轴距离，`b` 是黏滞阻尼系数，`g` 是重力加速度。取 `τ=b=0`，动能与重力势能之和应守恒。课程用粗细两种时步分离数值误差，再与 Drake 的状态积分和梯度对照。 [摆杆实现](https://github.com/RobotLocomotion/drake/blob/778ac9e2147ae4b9053db8489196f9d38cd5d9ad/examples/pendulum/pendulum_plant.cc#L41) · [教学代码](../../labs/P104/demo.py)

两连杆 `AcrobotPlant` 则构造随关节构型变化的质量矩阵 `M(q)` 和动力学偏差，用于求解广义加速度。轨迹优化的直接配点法把离散结点间的动态一致性写为非线性约束，依赖中点的状态、导数和输入。课程中的有界力矩示例只验证 OSQP 的建模和求解接口。 [两连杆实现](https://github.com/RobotLocomotion/drake/blob/778ac9e2147ae4b9053db8489196f9d38cd5d9ad/examples/acrobot/acrobot_plant.cc#L55) · [直接配点](https://github.com/RobotLocomotion/drake/blob/778ac9e2147ae4b9053db8489196f9d38cd5d9ad/planning/trajectory_optimization/direct_collocation.cc#L188)

[源码链路](SOURCE_MAP.md) · [环境与版本](ENV.md) · [实验和证据](EXPERIMENT.md) · [许可核查](LICENSE_REVIEW.md) · [课程入口](../../labs/P104/README.md)
