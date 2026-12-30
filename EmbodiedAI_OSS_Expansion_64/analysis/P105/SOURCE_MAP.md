# P105 Bullet3 源码地图

源码定位提交 `d3afe76132fc76b0f9b2359cbaef47a3766e7fbb`。C++ 代码路径与运行时使用的 PyBullet `3.2.7` wheel 分开记录。

| 入口 | 数据与职责 | 固定源码 |
| --- | --- | --- |
| `pybullet_connectPhysicsServer`、`pybullet_stepSimulation` | 选择连接方式，以 `physicsClientId` 查找客户端并提交步进命令 | [pybullet.c#L437](https://github.com/bulletphysics/bullet3/blob/d3afe76132fc76b0f9b2359cbaef47a3766e7fbb/examples/pybullet/pybullet.c#L437) · [pybullet.c#L345](https://github.com/bulletphysics/bullet3/blob/d3afe76132fc76b0f9b2359cbaef47a3766e7fbb/examples/pybullet/pybullet.c#L345) |
| `PhysicsDirect::submitClientCommand` | 直接把本地命令派发给命令处理器，再读取状态 | [PhysicsDirect.cpp#L1412](https://github.com/bulletphysics/bullet3/blob/d3afe76132fc76b0f9b2359cbaef47a3766e7fbb/examples/SharedMemory/PhysicsDirect.cpp#L1412) |
| `btDiscreteDynamicsWorld::internalSingleStepSimulation` | 预测自由运动，离散碰撞检测、岛拆分、约束求解、变换积分 | [btDiscreteDynamicsWorld.cpp#L452](https://github.com/bulletphysics/bullet3/blob/d3afe76132fc76b0f9b2359cbaef47a3766e7fbb/src/BulletDynamics/Dynamics/btDiscreteDynamicsWorld.cpp#L452) |
| `btCollisionWorld::performDiscreteCollisionDetection` | 刷新包围盒、计算候选对并派发窄相算法 | [btCollisionWorld.cpp#L220](https://github.com/bulletphysics/bullet3/blob/d3afe76132fc76b0f9b2359cbaef47a3766e7fbb/src/BulletCollision/CollisionDispatch/btCollisionWorld.cpp#L220) |
| `btSequentialImpulseConstraintSolver::solveGroup` | 组装约束数据并迭代接触与关节行，更新速度和冲量 | [btSequentialImpulseConstraintSolver.cpp#L1858](https://github.com/bulletphysics/bullet3/blob/d3afe76132fc76b0f9b2359cbaef47a3766e7fbb/src/BulletDynamics/ConstraintSolver/btSequentialImpulseConstraintSolver.cpp#L1858) |
| `pybullet_setJointMotorControl2`、`pybullet_getContactPointData` | 设置关节目标和力上限，查询接触点及法向力 | [pybullet.c#L3589](https://github.com/bulletphysics/bullet3/blob/d3afe76132fc76b0f9b2359cbaef47a3766e7fbb/examples/pybullet/pybullet.c#L3589) · [pybullet.c#L10051](https://github.com/bulletphysics/bullet3/blob/d3afe76132fc76b0f9b2359cbaef47a3766e7fbb/examples/pybullet/pybullet.c#L10051) |
| `App_HelloWorld` | 官方 C++ 刚体例子，以 1/60 秒推进并输出世界坐标，重力沿世界 `-Y` | [HelloWorld.cpp#L43](https://github.com/bulletphysics/bullet3/blob/d3afe76132fc76b0f9b2359cbaef47a3766e7fbb/examples/HelloWorld/HelloWorld.cpp#L43) |
| `Test_Collision` | 比较 GJK/EPA、MPR 与解析球间距离，并检查高度场过滤 | [collision/main.cpp#L237](https://github.com/bulletphysics/bullet3/blob/d3afe76132fc76b0f9b2359cbaef47a3766e7fbb/test/collision/main.cpp#L237) |

课程例子取 `-Z` 为重力方向。法向力字段为 `getContactPoints` 元组的索引 `9`，读取发生在该客户端步进之后。官方原生例子的落体轴与课程用例不同，比较高度时应分别读取 Y、Z。 [SDK 小例](../../labs/P105/optional_upstream/sdk_demo.py)
