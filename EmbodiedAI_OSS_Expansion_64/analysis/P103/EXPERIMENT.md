# P103 差速车、仿真时钟与 TF

案例使用发行版自带的 `diff_drive.sdf`，官方烟测先校验 SDF，再在无界面服务器运行固定的 150 个仿真步。ROS 2 课程探针用同一个世界，等待 `/clock` 和至少一对同戳里程计与 TF，然后发送 0.4 m/s 的前向指令持续 3 s 仿真时间，并发送零速持续 2 s。地面小车的模型与速度约束来自官方 SDF，测试关心里程计与 TF 同源一致性。

| 验证 | 实跑结果 | 证据 |
| --- | --- | --- |
| L0 时钟及位姿契约 | 7 个用例通过，覆盖四元数符号等价、正常时钟步进及坐标系错误、时间戳错配、位置不同、时钟倒退、过期位姿五类负例。 | [离线测试](../../runs/W50/P103/20261230T063204Z-offline.LqZqPm/stderr.log) [示例输出](../../runs/W50/P103/20261230T063204Z-offline.TpFgLI/stdout.log) |
| 官方 SDF | 通过解析校验，在服务端加载 `diff_drive`、1 ms 物理配置与两辆 DiffDrive 小车，运行 150 步后退出。 | [仿真日志](../../runs/W50/P103/20261230T063205Z-official.YOmi5Z/stdout.log) |
| L1 ROS 2 桥接 | 收到 5999 次时钟推进、5 对同戳里程计与 TF，从 `vehicle_blue/odom` 到 `vehicle_blue/chassis`。前向轮式里程计 1.1988 m，停车速度 0 m/s。最后一帧里程计比时钟落后 1 s，符合世界文件 1 Hz 的发布频率。 | [测量](../../runs/W50/P103/20261230T063208Z-contract.nQAnpZ/stdout.log) [桥接](../../runs/W50/P103/20261230T063208Z-contract.nQAnpZ/bridge.log) [仿真](../../runs/W50/P103/20261230T063208Z-contract.nQAnpZ/gazebo.log) |
| 上游 C++ 集成测试 | 精选 `OdomFrameId` 和 `Pose_VFrameId` 两项均通过。编译源文件在运行时与发行 tag 的 Git 对象核对，链接容器中同版 Gazebo 8.16.0 库。 | [测试输出](../../runs/W50/P103/20261230T063738Z-upstream-test.otfga9/stdout.log) [原始 XML](../../runs/W50/P103/20261230T063738Z-upstream-test.otfga9/diff-drive-test.xml) [源码对象](../../runs/W50/P103/20261230T063738Z-upstream-test.otfga9/upstream-test-blobs.txt) |

位姿对必须共享时间戳、父子坐标系，平移误差最多 1 µm，旋转按归一化四元数比较。探针要求前向轮式里程计超过 0.5 m、横向漂移低于 0.08 m、最后速度低于 0.05 m/s、最后位姿年龄不超过 1.2 s。遮挡或传感器噪声需要额外场景。本案例的位移来自轮式里程计。

[复跑命令](../../labs/P103/README.md)
