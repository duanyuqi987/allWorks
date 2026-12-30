# P105 Bullet3

原记录 A10，归入 W51。`bulletphysics/bullet3` 的数字仓库 ID 为 `1605598`，公开源码在 `master`。本章定位到提交 `d3afe76132fc76b0f9b2359cbaef47a3766e7fbb`。Git 树追踪 7,603 个条目，主工作树稀疏检出 160 个文件。PyBullet 是 Bullet 的 Python 接口，旧课题 P012 `gym-pybullet-drones` 在其上封装无人机环境。 [固定源码](https://github.com/bulletphysics/bullet3/tree/d3afe76132fc76b0f9b2359cbaef47a3766e7fbb) · [旧课题](../../../projects/W27/P012/status.md)

物理求解每步从碰撞体的轴对齐包围盒构造候选对，在窄相阶段计算接触，再把接触与关节约束交给求解器。`btSequentialImpulseConstraintSolver` 迭代更新法向和摩擦等约束冲量，随后动力学世界更新刚体变换。PyBullet 的 `DIRECT` 把命令送到进程内的物理服务器，适合无头 CPU 回归。 [世界步进](https://github.com/bulletphysics/bullet3/blob/d3afe76132fc76b0f9b2359cbaef47a3766e7fbb/src/BulletDynamics/Dynamics/btDiscreteDynamicsWorld.cpp#L452) · [冲量求解](https://github.com/bulletphysics/bullet3/blob/d3afe76132fc76b0f9b2359cbaef47a3766e7fbb/src/BulletDynamics/ConstraintSolver/btSequentialImpulseConstraintSolver.cpp#L1858)

独立实验将一维解析落体与实际 `getContactPoints` 的首次触地时间对比，静止法向力以 `mg` 作参照。同时单独建立固定基座的滑动关节，将目标行程 `0.2 m` 与反馈位置比较。两个对象分置，避免接触与关节控制互相干扰。 [课程代码](../../labs/P105/optional_upstream/sdk_demo.py)

[源码链路](SOURCE_MAP.md) · [环境与版本](ENV.md) · [实验和证据](EXPERIMENT.md) · [许可核查](LICENSE_REVIEW.md) · [课程入口](../../labs/P105/README.md)
