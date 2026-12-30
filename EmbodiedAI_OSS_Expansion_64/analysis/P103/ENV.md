# P103 环境与发行版锁

宿主 Ubuntu 22.04.5 x86_64，已有 `/opt/ros/humble`。宿主的 `/usr/bin/gz` 来自 Gazebo Classic 11。本课使用本地镜像 `yuanling-roverlab@sha256:97caaee6e5606e736238d46df2bd0db4c1f54d85b44bb66f299016a08fdcf7b9`，镜像中的 `gz sim --versions` 返回 `8.16.0`，ROS 2 Humble 提供 `rclpy`、`Clock`、`Odometry` 和 `TFMessage`。 [环境版本输出](../../runs/W50/P103/20261230T063204Z-env.laj2Ac/stdout.log) [运行锁](../../labs/P103/requirements.lock)

Humble 默认 Gazebo 组合为 Fortress，本机镜像的 Harmonic 组合使用 OSRF 提供的 `ros-humble-ros-gzharmonic-bridge=0.244.12-3jammy`。Gazebo 运行版对应上游 tag `gz-sim8_8.16.0`，提交 `1f03fd8b5c61b68361dd5a8ea42532873eae810a`。官方 `diff_drive.sdf` 的 SHA-256 是 `6d6a182ed978681656cf8ffa24b62fe102ec14459e7d2d2fa205cfb299a17375`。镜像中随包文件和源码发布版世界文件具有相同 SHA-256。 [发布与 ROS 2 配对](https://gazebosim.org/docs/harmonic/ros_installation/) [发行版 SDF](https://github.com/gazebosim/gz-sim/blob/1f03fd8b5c61b68361dd5a8ea42532873eae810a/examples/worlds/diff_drive.sdf) [随包文件校验](../../runs/W50/P103/20261230T063204Z-env.laj2Ac/world.sha256)

上游 C++ 回归使用同标签的测试源和夹具，只构建所选 GTest 程序。原版测试源码以 Git 对象值逐项比对，生成的测试配置指向隔离容器内的源码、输出目录和 8.16.0 发行库。 [测试编译与执行](../../labs/P103/upstream-case.sh) [测试输入对象](../../runs/W50/P103/20261230T063738Z-upstream-test.otfga9/upstream-test-blobs.txt)

运行以普通用户启动只读容器，限制 3 核和 4 GiB。Gazebo 使用 `-s` 服务器模式，挂载限于本课脚本与本次输出。独立网络命名空间内使用回环地址、ROS 域 103 与本课 Gazebo Transport 分区。L0 仅依赖 Python 3.10 标准库。 [执行入口](../../labs/P103/setup.sh)
