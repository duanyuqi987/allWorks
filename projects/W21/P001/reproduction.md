# P001 PX4 四旋翼 SIH复现

Python 3.10.12、GCC 12.3、CMake 4.5.1 和锁定子模块构建官方 px4_sitl_sih。运行时采用软件建模、固定速率 1 倍和回环隔离。带 Gazebo Classic 的宿主 CMake 查找被对该目标关闭。

## 复跑

~~~bash
cd /media/ps/lanyuebot/ThirdWorks/allWorks
bash tools/run-check.sh W21 P001 build 1600 -- bash "$PWD/projects/W21/P001/build.sh" -DCMAKE_DISABLE_FIND_PACKAGE_gazebo=TRUE
bash tools/run-check.sh W21 P001 official 65 -- unshare --user --map-root-user --net --kill-child bash "$PWD/projects/W21/P001/run-sih.sh"
~~~

原版 SIH 发布 3 条姿态输出。独立运行读取模拟状态，arming_state 为 1（未解锁）。mathlib 9 项通过，共执行 256651 个断言。

构建时发现 Conda/ROS 的动态库路径优先导致 IDL 生成器绑定错误。本课程构建脚本清理该进程继承的搜索路径。

| 阶段 | 命令 | 日志 |
| --- | --- | --- |
| 构建 | [复跑命令](../../../runs/W21/P001/20261230T014428Z-build.ANYUCr/argv.sh) | [原始日志](../../../runs/W21/P001/20261230T014428Z-build.ANYUCr/stdout.log) |
| 官方案例 | [复跑命令](../../../runs/W21/P001/20261230T014720Z-official.ZAuIhv/argv.sh) | [原始日志](../../../runs/W21/P001/20261230T014720Z-official.ZAuIhv/stdout.log) |
| 内置测试 | [复跑命令](../../../runs/W21/P001/20261230T014932Z-upstream-test.uHMvv0/argv.sh) | [原始日志](../../../runs/W21/P001/20261230T014932Z-upstream-test.uHMvv0/stdout.log) |
| 状态对照 | [复跑命令](../../../runs/W21/P001/20261230T014934Z-contract.mNGmCR/argv.sh) | [原始日志](../../../runs/W21/P001/20261230T014934Z-contract.mNGmCR/stdout.log) |
