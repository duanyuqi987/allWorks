# P014 Fast-Planner 官方 CPU 仿真与课程回归

## 官方入口与实际环境

上游 README 使用 Ubuntu 18.04/20.04 的 ROS 1，先运行 `roslaunch plan_manage rviz.launch`，再运行 `roslaunch plan_manage kino_replan.launch`，用 RViz 的 `2D Nav Goal` 发送目标。工作站使用 Ubuntu 22.04.5 x86_64。本轮容器安装 Jammy 的 ROS 1 系统包，`roscpp` 1.15.14、Catkin 0.8.10、系统 Python 3.10.12、GCC 11.4、Eigen 3.4 和 NLopt 2.7.1。运行原 `kino_replan.launch` 的 CPU 点云路径，由探针向同一目标话题发送请求。 [上游安装说明](https://github.com/HKUST-Aerial-Robotics/Fast-Planner/blob/41be219fe4ecc43bf0e0c2b42a523f8755ccc0bd/README.md#L127) [官方演示](https://github.com/HKUST-Aerial-Robotics/Fast-Planner/blob/41be219fe4ecc43bf0e0c2b42a523f8755ccc0bd/README.md#L187) [镜像锁定](lock.json)

容器使用独立网络命名空间、回环 ROS master 和普通用户权限，挂载仅有课程脚本、当前运行目录和本项目 Catkin 副本。依赖包由已签名的 Ubuntu 缓存索引求解，校验所有 214 个 `.deb` 的 SHA-256 后离线构建镜像。消息探针使用 `python3-geometry-msgs`、`python3-nav-msgs` 和 `python3-sensor-msgs`，官方控制器由 `libnodeletlib-tools` 提供的 `nodelet` 启动。 [构建入口](setup-ros1-jammy.sh) [包校验清单](../../../runs/W28/P014/20261230T060003Z-env.rS4ddm/packages.sha256)

仿真点云由 `std::random_device` 初始化，逐次运行的场景不同。探针日志保存全局 `PointCloud2.data` 的 SHA-256、点数和实际目标。探针以起点正 x 方向 1.25 m 为目标，默认飞行高度 1 m。课程搜索测试使用固定的 8 m × 8 m × 4 m 体素地图、0.1 m 分辨率和同一组起终点，第二次在起点周围加入占据。多项式测试输入为三个固定航点和两段时长。 [随机源](https://github.com/HKUST-Aerial-Robotics/Fast-Planner/blob/41be219fe4ecc43bf0e0c2b42a523f8755ccc0bd/uav_simulator/map_generator/src/random_forest_sensing.cpp#L25) [仿真探针](check-ros1.py) [固定地图](kinodynamic-route.cpp) [多项式输入](poly-host.cpp)

~~~bash
cd /media/ps/lanyuebot/ThirdWorks/allWorks
bash tools/run-check.sh W28 P014 env 460 -- bash "$PWD/projects/W28/P014/setup-ros1-jammy.sh"
bash tools/run-check.sh W28 P014 build 430 -- bash "$PWD/projects/W28/P014/run-ros1-build.sh"
bash tools/run-check.sh W28 P014 official 105 -- bash "$PWD/projects/W28/P014/run-ros1-case.sh"
bash tools/run-check.sh W28 P014 upstream-test 150 -- bash "$PWD/projects/W28/P014/run-ros1-case.sh" test
bash tools/run-check.sh W28 P014 contract 100 -- bash "$PWD/projects/W28/P014/run-ros1-case.sh" route
bash tools/run-check.sh W28 P014 contract 120 -- unshare --user --map-root-user --net --kill-child \
  bash "$PWD/projects/W28/P014/run-poly-host.sh"
~~~

`run-check.sh` 为每次运行分配目录并记录命令、提交、退出码和日志。容器退出钩子负责停止本次进程，执行中可用 `Ctrl+C` 结束。Catkin 兼容修改只在 `cache/P014/<commit>/catkin` 的私有源码副本生效。修改包含两个消息依赖声明、编译标准 C++17、Boost 占位符限定名、Eigen 整数下标和 `uav_utils` 测试链接修正。离屏工作区忽略 `multi_map_server` 的嵌套消息包与 `rviz_plugins`，单机仿真使用 `map_generator` 和独立 `quadrotor_msgs`。 [兼容构建入口](run-ros1-build.sh)

## 实测结果

| 项目 | 结果 | 证据 |
| --- | --- | --- |
| 容器环境 | 通过。消息导入、`nodelet` 解析和回环 `roscore` 版本读取均通过。 | [日志](../../../runs/W28/P014/20261230T060003Z-env.rS4ddm/stdout.log) |
| 兼容构建 | 通过。重新编译并找到 `devel/lib/plan_manage/fast_planner_node`。 | [构建日志](../../../runs/W28/P014/20261230T060450Z-build.is4Gnt/stdout.log) [兼容补丁](../../../runs/W28/P014/20261230T060450Z-build.is4Gnt/jammy-compat.patch) |
| 官方仿真 | 三次通过。最后一轮全局图 296350 点、局部 3973 点，轨迹 1 含 12 个 B 样条控制点、时长 1.689 s。终端位置命令约为 `(-17.751, 0, 1.000)` m，速度与加速度为零。里程计平面移动 1.219 m，终端平面误差 0.0299 m，停稳速度 0.0374 m/s，实测高度低于终端命令 0.388 m。 | [第一轮](../../../runs/W28/P014/20261230T060151Z-official.UMXAi7/stdout.log) [第二轮](../../../runs/W28/P014/20261230T060230Z-official.JpLfLm/stdout.log) [第三轮](../../../runs/W28/P014/20261230T060628Z-official.O6sRnR/stdout.log) [节点日志](../../../runs/W28/P014/20261230T060628Z-official.O6sRnR/launch.log) |
| 上游 GTest | 兼容构建后通过。`uav_utils` 实际执行 3 个套件、7 个用例，全部通过。测试源文件与上游一致。Catkin 文本汇总中的 14 同时累计父节点和子套件，计数取 GTest XML 的 7 个 `testcase`。 | [原链接失败](../../../runs/W28/P014/20261230T060358Z-upstream-test.Goesnu/stderr.log) [链接兼容补丁](../../../runs/W28/P014/20261230T060450Z-build.is4Gnt/uav-utils-jammy.patch) [执行结果](../../../runs/W28/P014/20261230T060517Z-upstream-test.vbkCt2/stdout.log) [原始 XML](../../../runs/W28/P014/20261230T060517Z-upstream-test.vbkCt2/gtest-uav_utils-test.xml) |
| 课程搜索 | 两次通过。自由路径 `REACH_END`，233 个样本均在未占据体素内，相邻样本最大位移 0.01795 m。围住起点后仅扩展起点，开放队列耗尽并返回 `NO_PATH`。 | [结果](../../../runs/W28/P014/20261230T060628Z-contract.ZDmecZ/stdout.log) [输入摘要](../../../runs/W28/P014/20261230T060628Z-contract.ZDmecZ/inputs.sha256) |
| 课程多项式 | 通过。时长 5 s，三航点匹配。中间结点两侧速度差为 0.0000753 m/s、加速度差为 0.000327 m/s²，终端速度和加速度均低于断言容差。 | [新鲜复验](../../../runs/W28/P014/20261230T060003Z-contract.NJLw1W/stdout.log) |

官方仿真的实测高度偏差保留了默认配置的行为。控制器重力补偿质量 0.74 kg，模拟器动力学质量 0.98 kg，终端位置命令的垂直比例系数为 6.2，静态平衡推导高度差为约 0.380 m。探针要求终端命令距目标小于 0.12 m，里程计在平面误差小于 0.12 m、高度偏差符合静态平衡推导值 ±0.08 m、速度低于 0.15 m/s 的范围内持续 0.5 s。关闭阶段 `pcl_render_node` 在收到 `SIGINT` 后返回 `-6`，日志出现 Boost 互斥锁异常。该异常在功能测量之后发生，容器已回收。 [控制器质量](https://github.com/HKUST-Aerial-Robotics/Fast-Planner/blob/41be219fe4ecc43bf0e0c2b42a523f8755ccc0bd/fast_planner/plan_manage/launch/simulator.xml#L60) [模拟器质量](https://github.com/HKUST-Aerial-Robotics/Fast-Planner/blob/41be219fe4ecc43bf0e0c2b42a523f8755ccc0bd/uav_simulator/so3_quadrotor_simulator/src/dynamics/Quadrotor.cpp#L16) [力计算](https://github.com/HKUST-Aerial-Robotics/Fast-Planner/blob/41be219fe4ecc43bf0e0c2b42a523f8755ccc0bd/uav_simulator/so3_control/src/SO3Control.cpp#L55) [退出错误](../../../runs/W28/P014/20261230T060628Z-official.O6sRnR/launch.log)

## 前期运行记录

主机为 Ubuntu 22.04.5 x86_64，GCC 12.3、Eigen 3.4。仓库根许可证为 GPL-3.0，多项式文件头另注明 LGPL 3.0 或更高版本。原上游头文件在 Eigen 3.4 下因浮点矩阵下标编译失败，主机课程命令仅在运行目录生成将两个循环下标改为整数的临时头文件。编译还报告未调用的 `getMeanVel()` 缺少返回值。

| 阶段 | 实跑结果 | 证据 |
| --- | --- | --- |
| ROS 1 部署 | 两轮官方 Noetic 镜像层下载超时。备用 Ubuntu 22.04 容器已取得索引并下载部分依赖，构建在约 20 分钟时中止 | [Noetic 下载](../../../runs/W28/P014/20261230T015042Z-env.anvY14/stdout.log) [Ubuntu 备用构建](../../../runs/W28/P014/20261230T015844Z-env.GwXxmu/stderr.log) |
| 官方案例及上游测试 | 初次记录时等待 ROS 1 环境 | [官方案例](https://github.com/HKUST-Aerial-Robotics/Fast-Planner/blob/41be219fe4ecc43bf0e0c2b42a523f8755ccc0bd/README.md#L190) |
| 课程断言 | 三航点均通过，时长 5 s。中间结点两侧速度差约 0.000075 m/s，加速度差约 0.000327 m/s²，积分 jerk 量 2.57176，终端速度和加速度均小于断言容差 | [结果](../../../runs/W28/P014/20261230T021613Z-contract.aWheH6/stdout.log) [原始编译失败](../../../runs/W28/P014/20261230T021335Z-contract.8ioAlz/stderr.log) |

最初的线上镜像上下文为本目录的 [Dockerfile](Dockerfile)。主机轨迹仅覆盖独立数值实现。

### Jammy 替代环境准备

较小的官方 `ros:noetic-ros-core-focal` 也在获取阶段超时。复用工作站已有的 `osrf/ros:humble-desktop` 镜像作为独立构建基础，经 Ubuntu 已签名的 Jammy 索引求解出 207 个新装包、2 个更新，下载体积 20.6 MB。所需的 ROS 2 包移除只发生在临时构建层。

| 检查 | 实测结果 | 证据 |
| --- | --- | --- |
| Noetic 最小镜像 | 下载返回 124 | [日志](../../../runs/W28/P014/20261230T024754Z-env.8Y5sd1/stdout.log) |
| 可用 Ubuntu 基础镜像 | 原先选用的镜像站连接失败，改用可达镜像站后取得签名清单与索引 | [第一次](../../../runs/W28/P014/20261230T024923Z-env.YtsIAc/stderr.log) [重试](../../../runs/W28/P014/20261230T025116Z-env.RE9xII/stderr.log) |
| ROS 1 依赖求解 | 核验 Ubuntu 来源签名及其包索引摘要，容器的离线 APT 模拟退出 0 | [依赖计划](../../../runs/W28/P014/20261230T025452Z-env.Ssg957/stdout.log) [签名核验](../../../runs/W28/P014/20261230T025452Z-env.Ssg957/stderr.log) [下载清单](../../../runs/W28/P014/20261230T025516Z-env.aY8XCA/stdout.log) |

依赖包共 209 个，已逐包按签名索引的 SHA-256 校验。Ubuntu 的旧 ROS 2 Python 模块和 ROS 1 包在 `catkin_pkg` 文件上重叠，隔离构建先移除旧模块，再安装 ROS 1 依赖。 [依赖完整性](../../../runs/W28/P014/20261230T025548Z-env.53EjXh/packages.sha256) [首次文件冲突](../../../runs/W28/P014/20261230T025656Z-env.F9SGvE/stderr.log)

后续首轮容器案例显示 `geometry_msgs` 缺失。补齐消息包后，第二轮报告 `nodelet` 可执行程序缺失。补齐 `libnodeletlib-tools` 后，原 launch 进入执行并复现默认质量配置的三维终点误差。上游 GTest 首次编译则暴露 `uav_utils` 头文件包链接不存在的同名库。 [消息导入](../../../runs/W28/P014/20261230T030349Z-official.Zjoao5/stderr.log) [节点启动](../../../runs/W28/P014/20261230T055621Z-official.u9sQXB/launch.log) [三维终点检查](../../../runs/W28/P014/20261230T060003Z-official.Jk91W4/stderr.log) [原测试链接](../../../runs/W28/P014/20261230T060358Z-upstream-test.Goesnu/stderr.log)

## 本次验收证据

| 阶段 | 命令 | 输出 | 退出码 |
| --- | --- | --- | --- |
| 环境 | [命令](../../../runs/W28/P014/20261230T060003Z-env.rS4ddm/argv.sh) | [输出](../../../runs/W28/P014/20261230T060003Z-env.rS4ddm/stdout.log) | [退出码](../../../runs/W28/P014/20261230T060003Z-env.rS4ddm/exit-code.txt) |
| 官方案例 | [命令](../../../runs/W28/P014/20261230T060628Z-official.O6sRnR/argv.sh) | [输出](../../../runs/W28/P014/20261230T060628Z-official.O6sRnR/stdout.log) | [退出码](../../../runs/W28/P014/20261230T060628Z-official.O6sRnR/exit-code.txt) |
| 上游测试 | [命令](../../../runs/W28/P014/20261230T060517Z-upstream-test.vbkCt2/argv.sh) | [输出](../../../runs/W28/P014/20261230T060517Z-upstream-test.vbkCt2/stdout.log) | [退出码](../../../runs/W28/P014/20261230T060517Z-upstream-test.vbkCt2/exit-code.txt) |
| 课程断言 | [命令](../../../runs/W28/P014/20261230T060628Z-contract.ZDmecZ/argv.sh) | [输出](../../../runs/W28/P014/20261230T060628Z-contract.ZDmecZ/stdout.log) | [退出码](../../../runs/W28/P014/20261230T060628Z-contract.ZDmecZ/exit-code.txt) |
