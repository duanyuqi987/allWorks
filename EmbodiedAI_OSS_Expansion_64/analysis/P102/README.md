# P102 Webots

P102 对应 W50 的 A07。Webots 用 WBT 描述世界，用控制器 API 读写设备。差速课程在基本几何体构成的虚拟场景里验证电机速度、编码器采样、车体参考位姿和里程计。适用场景包括控制循环、传感器数据契约与里程计可复现实验。 [Webots 上游](https://github.com/cyberbotics/webots)

源码与运行均锁定上游 R2025a Linux x86_64 发行版提交 `c6793d8f7230a311c4bc2a3101d9f1a8bc0aa01b`。初次登记的 `master` 快照 `7e757d2c236c48420a8db4b82f5676628440daee` 用于版本对照，运动学差速实现仅许可证头年份不同。 [源码入口](SOURCE_MAP.md) [官方 R2025a 发布](https://github.com/cyberbotics/webots/releases/tag/R2025a)

离线实验用固定轮距、轮半径和轮角增量验证直行、匀曲率转弯与编码器噪声。L1 场景通过 Webots 的 `RotationalMotor`、`PositionSensor` 和 `Supervisor` 设备接口建立运动学闭环。 [环境](ENV.md) [实验与结果](EXPERIMENT.md) [许可](LICENSE_REVIEW.md)
