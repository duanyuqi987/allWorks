# P126 运动学与 ROS 1 CPU 步态

在增量目录运行 `bash labs/P126/verify.sh all`。也可依次运行 `sources`、`env`、`build`、`offline`、`official`、`contract`。 [复现脚本](../../labs/P126/verify.sh)

| 阶段 | 实跑对象 | 结果与证据 |
| --- | --- | --- |
| L0 模型 | 原版 URDF 的四足链与 12 个运动关节，以及断链、缺足端和非有限轴三个负例 | 4 项通过。 [离线日志](../../runs/W58/P126/20261230T073112Z-offline.QP0eO0/stderr.log) |
| 官方 CPU 用例 | 原版 `quadruped_controller_node`、上游 `champ.urdf` 和 YAML。探针依次发送零速度、0.16 m/s 前进、零速度。 | 静止、行走、停止窗口收到 84、290、127 条关节状态。观察到两种对角支撑模式，关节相对静止目标的最大变化约 0.37981 rad，恢复静止目标后的最大残差为 0。 [ROS 日志](../../runs/W58/P126/20261230T073113Z-official.zOMg99/launch.log) · [机读指标](../../runs/W58/P126/20261230T073113Z-official.zOMg99/metrics.json) |
| 独立 libchamp 自动化 | 用上游几何配置、固定 5 ms 采样直接调用机身、步态及逆运动学。验证正逆闭环、对角步态、三轴速度裁剪和单腿不可达目标。 | 4 项通过。站姿足端闭环误差为 `2.58e-8 m`，左前足抬升峰值约 `0.04133 m`。 [自动化指标](../../runs/W58/P126/20261230T073118Z-contract.27ReCk/metrics.json) |

ROS 用例验证的是关节目标及规划相位。足端载荷、真实力矩、状态估计、导航、Gazebo 动力学和 RViz 可视化留待对应配置验证。固定 CHAMP 与 libchamp 的文件树未发现独立测试套件，原版控制器实跑和课程断言各有单独证据。 [源码索引](SOURCE_INDEX.md) · [阶段状态](status.md)
