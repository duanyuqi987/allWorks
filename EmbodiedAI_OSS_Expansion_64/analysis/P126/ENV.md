# P126 运行环境

固定源码使用 Catkin、`roscpp` 和 `roslaunch`。上游 README 指定 Ubuntu 16.04 的 ROS Kinetic 与 Ubuntu 18.04 的 ROS Melodic。本机装有 ROS 2 Humble，本轮原版节点使用已有 Jammy 容器里的 Debian ROS 1 包构建与执行。 [上游依赖](https://github.com/chvmp/champ/blob/7f7d91724dc9cae43d5c3868821f4f8b79877d1a/README.md#L17) · [P014 容器来源](../../../projects/W28/P014/reproduction.md)

| 项目 | 已验证配置 |
| --- | --- |
| 容器 | `allworks-p014-ros1:jammy-offline`，镜像 ID `sha256:ddc4b6907c9451bc943b45a8b5fcf616f6c0abb7aeccac2270ed3edad0c0dbe8` |
| ROS 1 | `roscpp` 1.15.14、Catkin 0.8.10、`urdf` 1.13.2、GCC 11.4.0、系统 Python 3.10.12 |
| 源码 | CHAMP `7f7d917…`、libchamp `5572f505…`，以及上游 CMake 期望目录中的 `yocs_velocity_smoother` `5950b007…` |
| 执行 | 容器禁用外部网络，实际接口仅 `lo`。ROS master 地址为 `127.0.0.1:11311`。启动入口关闭关节轨迹发布。 |

Catkin 构建固定原版 `quadruped_controller_node` 目标。全量目标构建在 GCC 11.4 遇到独立状态估计模块的兼容错误，涉及 libchamp 中 `Time now = now()` 和 `state_estimation.cpp` 的未限定 Boost 占位符。通过单独构建控制器及其依赖获得本轮结果，状态估计、Gazebo 和 Humble 适配另有各自验证边界。 [全量失败日志](../../runs/W58/P126/20261230T072745Z-build.S1AuWk/stderr.log) · [控制器构建](../../runs/W58/P126/20261230T073106Z-build.TEdFtB/stdout.log)

源准备阶段可以从公开上游取回缺失的固定 Git 对象，并校验子模块及依赖归档的 SHA-256。容器使用只读源输入参加运行，构建写入 `envs/P126`，输出写入 `runs/W58/P126`。 [准备脚本](../../labs/P126/prepare-sources.sh) · [环境探针](../../runs/W58/P126/20261230T073106Z-env.wRqTlD/stdout.log)
