# P103 Gazebo Sim

P103 对应 W50 的 A08。Gazebo Sim 将 SDFormat 世界和模型转为实体与组件，由系统插件按仿真时步处理物理、控制、传感器和场景。ROS 2 通过独立的 `ros_gz_bridge` 转换类型。项目适合验证虚拟机器人接口，物理与传感器由所选世界和插件决定。 [Gazebo Sim 上游](https://github.com/gazebosim/gz-sim)

源码与运行均锁定 Gazebo Harmonic `8.16.0` 发行标签的提交 `1f03fd8b5c61b68361dd5a8ea42532873eae810a`。本机桥接运行使用 ROS 2 Humble。初次登记的 `main` 快照 `baf621400bdf517dd4628af70038891c8627e7c5` 版本为 `11.0.0~pre3`，仅用于版本对照。两个源版本的 `diff_drive.sdf` 与镜像随包世界文件逐字节一致。 [源码版本](https://github.com/gazebosim/gz-sim/blob/1f03fd8b5c61b68361dd5a8ea42532873eae810a/CMakeLists.txt#L6) [运行标签](https://github.com/gazebosim/gz-sim/tree/gz-sim8_8.16.0)

官方 `diff_drive.sdf` 中虚拟小车接受前进速度、角速度并输出里程计与 TF。本课验证仿真时钟单调推进、位姿消息同戳同坐标系、虚拟差速里程计前进与停止。离线负例覆盖时间倒退、过期位姿、坐标系错误与数据不一致。 [源码调用链](SOURCE_MAP.md) [运行环境](ENV.md) [案例与指标](EXPERIMENT.md) [许可](LICENSE_REVIEW.md)
