# P103 源码调用链

源码引用固定在 `1f03fd8b5c61b68361dd5a8ea42532873eae810a`。运行示例使用 Harmonic 8.16.0 发行版的同名官方世界。

| 入口 | 读取内容与输出 | 源码 |
| --- | --- | --- |
| `examples/worlds/diff_drive.sdf` | SDFormat 1.6，物理步长 1 ms。`vehicle_blue` 在 `DiffDrive` 中绑定左右关节，轮距 1.25 m、半径 0.3 m，里程计输出 1 Hz。 | [世界配置](https://github.com/gazebosim/gz-sim/blob/1f03fd8b5c61b68361dd5a8ea42532873eae810a/examples/worlds/diff_drive.sdf#L19) [小车插件](https://github.com/gazebosim/gz-sim/blob/1f03fd8b5c61b68361dd5a8ea42532873eae810a/examples/worlds/diff_drive.sdf#L279) |
| `Server::Run` | 入口接受迭代次数和暂停状态，启动世界运行器。 | [`src/Server.cc:124`](https://github.com/gazebosim/gz-sim/blob/1f03fd8b5c61b68361dd5a8ea42532873eae810a/src/Server.cc#L124) |
| `SimulationRunner::Step` | 同步当前步信息，发布时钟与统计，处理实体变化并调度系统。`PublishStats` 使用仿真时间生成 Clock 消息。 | [`src/SimulationRunner.cc:1021`](https://github.com/gazebosim/gz-sim/blob/1f03fd8b5c61b68361dd5a8ea42532873eae810a/src/SimulationRunner.cc#L1021) [时钟发布](https://github.com/gazebosim/gz-sim/blob/1f03fd8b5c61b68361dd5a8ea42532873eae810a/src/SimulationRunner.cc#L512) |
| `DiffDrive::Configure` | 读取 SDF 轮距、半径及关节名称，为模型绑定 Gazebo Transport 速度与位姿话题。 | [`src/systems/diff_drive/DiffDrive.cc:170`](https://github.com/gazebosim/gz-sim/blob/1f03fd8b5c61b68361dd5a8ea42532873eae810a/src/systems/diff_drive/DiffDrive.cc#L170) [话题装配](https://github.com/gazebosim/gz-sim/blob/1f03fd8b5c61b68361dd5a8ea42532873eae810a/src/systems/diff_drive/DiffDrive.cc#L332) |
| `DiffDrive::PreUpdate` 与 `UpdateVelocity` | 将控制目标映射为轮关节速度，写入 ECS 的 `JointVelocityCmd` 供物理系统消费。 | [关节命令](https://github.com/gazebosim/gz-sim/blob/1f03fd8b5c61b68361dd5a8ea42532873eae810a/src/systems/diff_drive/DiffDrive.cc#L455) [速度映射](https://github.com/gazebosim/gz-sim/blob/1f03fd8b5c61b68361dd5a8ea42532873eae810a/src/systems/diff_drive/DiffDrive.cc#L609) |
| `DiffDrive::PostUpdate` 与 `UpdateOdometry` | 确认左右关节位置组件可读，用轮角和 `simTime` 更新里程计。TF 复制里程计的时间戳、坐标系、平移和旋转。 | [反馈更新](https://github.com/gazebosim/gz-sim/blob/1f03fd8b5c61b68361dd5a8ea42532873eae810a/src/systems/diff_drive/DiffDrive.cc#L514) [成对发布](https://github.com/gazebosim/gz-sim/blob/1f03fd8b5c61b68361dd5a8ea42532873eae810a/src/systems/diff_drive/DiffDrive.cc#L563) |

设轮半径为 $r$、轮距为 $b$，机体前向速度为 $v$、偏航角速度为 $\omega$。左、右轮转速分别为 $(v-\omega b/2)/r$ 和 $(v+\omega b/2)/r$，单位为 rad/s。插件按同一仿真时钟从 `JointPosition` 重建里程计，滑移与模型参数偏差会使里程计和世界坐标下的实际位姿产生偏差。课程主判据比较的是里程计与它对应的 TF。

`gz.msgs.Clock` → `/clock`，`gz.msgs.Odometry` → ROS `nav_msgs/msg/Odometry`，`gz.msgs.Pose_V` → ROS `tf2_msgs/msg/TFMessage`。桥接在 ROS 侧把小车 TF 话题映射到 `/tf`，速度通道从 ROS `Twist` 单向进入 Gazebo。 [Gazebo 安装及桥接文档](https://gazebosim.org/docs/harmonic/ros_installation/)

上游 `OdomFrameId` 与 `Pose_VFrameId` 在原始测试世界中分别核对里程计和 TF 的坐标系。课程探针额外跨 ROS 2 桥接核对同一对消息的时间戳与位姿。 [里程计测试](https://github.com/gazebosim/gz-sim/blob/1f03fd8b5c61b68361dd5a8ea42532873eae810a/test/integration/diff_drive_system.cc#L494) [TF 测试](https://github.com/gazebosim/gz-sim/blob/1f03fd8b5c61b68361dd5a8ea42532873eae810a/test/integration/diff_drive_system.cc#L609)
