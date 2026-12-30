# P102 源码调用链

源码引用固定在 `c6793d8f7230a311c4bc2a3101d9f1a8bc0aa01b`。案例 WBT 使用 ENU 世界坐标，控制周期和 `basicTimeStep` 同为 32 ms。两侧电机绕平行轴转动，车轮半径 0.032 m，轮距 0.136 m。 [课程场景](../../labs/P102/worlds/wheel_odometry.wbt)

| 入口 | 读取内容与输出 | 源码 |
| --- | --- | --- |
| `wb_robot_step` | 控制器提交本拍设备请求并读取仿真端的答复，随后读取本拍传感器。 | [`src/controller/c/robot.c:968`](https://github.com/cyberbotics/webots/blob/c6793d8f7230a311c4bc2a3101d9f1a8bc0aa01b/src/controller/c/robot.c#L968) |
| `wb_motor_set_velocity` | 将已校验的期望电机转速送入设备通信。案例用无限目标位置切换速度控制，转动速度单位为 rad/s。 | [`src/controller/c/motor.c:274`](https://github.com/cyberbotics/webots/blob/c6793d8f7230a311c4bc2a3101d9f1a8bc0aa01b/src/controller/c/motor.c#L274) [电机参考](https://cyberbotics.com/doc/reference/motor?version=R2025a) |
| `WbRobot::postFinalize` 与 `prePhysicsStep` | 初始化时识别无 `Physics` 且满足构型条件的运动学差速车，每拍调用运动学更新。 | [初始化](https://github.com/cyberbotics/webots/blob/c6793d8f7230a311c4bc2a3101d9f1a8bc0aa01b/src/webots/nodes/WbRobot.cpp#L240) [步进](https://github.com/cyberbotics/webots/blob/c6793d8f7230a311c4bc2a3101d9f1a8bc0aa01b/src/webots/nodes/WbRobot.cpp#L680) |
| `WbKinematicDifferentialWheels` | 识别成对电机、同半径圆柱、对称与平行的轮轴，然后按两侧实际轮速更新机器人平移与偏航。 | [构型识别](https://github.com/cyberbotics/webots/blob/c6793d8f7230a311c4bc2a3101d9f1a8bc0aa01b/src/webots/nodes/utils/WbKinematicDifferentialWheels.cpp#L90) [运动学积分](https://github.com/cyberbotics/webots/blob/c6793d8f7230a311c4bc2a3101d9f1a8bc0aa01b/src/webots/nodes/utils/WbKinematicDifferentialWheels.cpp#L32) |
| `WbPositionSensor::position` 与 `wb_position_sensor_get_value` | 仿真端读取关节位置，按设备参数可施加噪声和分辨率量化。控制器读取已采样的累计轮角。 | [仿真端采样](https://github.com/cyberbotics/webots/blob/c6793d8f7230a311c4bc2a3101d9f1a8bc0aa01b/src/webots/nodes/WbPositionSensor.cpp#L103) [控制器读数](https://github.com/cyberbotics/webots/blob/c6793d8f7230a311c4bc2a3101d9f1a8bc0aa01b/src/controller/c/position_sensor.c#L142) |
| `wb_supervisor_node_get_position` | 通过 Supervisor 得到世界系参考位姿的平移。课程同时读取方向矩阵，计算相对起点的航向。 | [`src/controller/c/supervisor.c:2108`](https://github.com/cyberbotics/webots/blob/c6793d8f7230a311c4bc2a3101d9f1a8bc0aa01b/src/controller/c/supervisor.c#L2108) |

记车轮半径为 $r$，轮距为 $b$，左右累计轮角变化为 $\Delta\theta_l$、$\Delta\theta_r$。弧长增量为 $\Delta s = r(\Delta\theta_l+\Delta\theta_r)/2$，偏航增量为 $\Delta\psi=r(\Delta\theta_r-\Delta\theta_l)/b$。课程里程计按常曲率的弦长积分，Webots 运动学模式按步内中点方向更新。两个估计均以无滑移差速结构为前提。实验把合成噪声加到每步轮角增量，单独保存无噪声与加噪估计。 [课程实现](../../labs/P102/demo.py)

上游 `supervisor_get_position_orientation_pose` 使用 NUE 测试世界，校核嵌套节点位置、方向矩阵和相对位姿追踪。测试控制器由同版 C 源编译，使用上游 Python 监督器接收结果并停止单例。 [上游断言](https://github.com/cyberbotics/webots/blob/c6793d8f7230a311c4bc2a3101d9f1a8bc0aa01b/tests/api/controllers/supervisor_get_position_orientation_pose/supervisor_get_position_orientation_pose.c) [测试监督器](https://github.com/cyberbotics/webots/blob/c6793d8f7230a311c4bc2a3101d9f1a8bc0aa01b/tests/default/controllers/test_suite_supervisor/test_suite_supervisor.py)
