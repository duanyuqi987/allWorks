# 增量项目验收

2026-12-30T15:40:56+08:00

64 条原始记录，55 个新增，7 条复用原项目，2 条组内复用，0 条待核验。

完整浅检出 7 个，稀疏检出 48 个，满足当前项目全部阶段的有 24 个。

静态源码检查通过 53 个，解析失败 2 个。

| 阶段 | 通过 | 受阻 | 失败 | 待执行 | 无独立测试 | 证据有误 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 源码检出 | 55 | 0 | 0 | 0 | 0 | 0 |
| 环境 | 24 | 4 | 0 | 27 | 0 | 0 |
| 源码分析 | 28 | 0 | 0 | 27 | 0 | 0 |
| 离线实验 | 24 | 0 | 0 | 31 | 0 | 0 |
| 官方案例 | 24 | 4 | 0 | 27 | 0 | 0 |
| 上游测试 | 22 | 0 | 0 | 31 | 2 | 0 |
| 课程自动化 | 24 | 0 | 0 | 31 | 0 | 0 |

[64 周路线](../docs/64周学习路线.md) · [原始记录对照](../inventory/cross_reference.md)

| 项目 | 仓库 | 检出 | 官方案例 | 上游测试 | 实测或阻塞 |
| --- | --- | --- | --- | --- | --- |
| [P096](../analysis/P096/status.md) | google-deepmind/mujoco | 稀疏检出 | 通过 | 通过 | MuJoCo 4.2.0 在 CPU 上完成官方 humanoid 的 50 步、自由落体接触、Euler 与 RK4 能量对照和 MJCF/URDF 等价验证。上游 8 项，离线 4 项，真实契约 4 项及 C++ 对照通过。审计稀疏检出 160/2553 条路径。 |
| [P097](../analysis/P097/status.md) | google-deepmind/mujoco_warp | 稀疏检出 | 通过 | 通过 | 原版摆杆基准两世界各 16 步，数学测试 29 项通过。Warp CPU/CUDA 与原生 MuJoCo 的 qpos 最大差约 3.12e-7，批内世界差为 0。 |
| [P098](../analysis/P098/status.md) | google-deepmind/dm_control | 稀疏检出 | 通过 | 通过 | dm_control 1.0.54 与 MuJoCo 4.2.0 在 CPU 上完成官方 cartpole/balance 的 20 步，同种子逐样本一致。上游 4 项、离线 3 项、真实契约 2 项通过。审计稀疏检出 160/2483 条路径。 |
| [P099](../analysis/P099/status.md) | Genesis-Embodied-AI/genesis-world | 稀疏检出 | 通过 | 通过 | 固定 Genesis 1.7.0 原版双箱接触在 CPU 上比较两种接触算法，各 8 步，观察到 2–5 及 1–8 个接触点。课程真实落体推进 160 步，首次接触 0.310 s，结束球心高度 0.049892 m。上游两种 CPU 数组模式通过，独立离线六项通过。 |
| [P100](../analysis/P100/status.md) | newton-physics/newton | 稀疏检出 | 通过 | 通过 | Newton 固定源码的 CPU 双摆完成默认 100 帧。114 个 CPU 上游用例与 224 个子测试通过，独立复跑两刚体位置和姿态序列的最大差为 0。 |
| [P101](../analysis/P101/status.md) | isaac-sim/IsaacSim | 稀疏检出 | 通过 | 通过 | 固定 6.3 Git 提交的官方原版 Hello World 在 Isaac Sim 4.5.0.0 完成 100 次 Kit 更新。CPU PhysX 合成立方体完成 240 步，首次触地 0.5083 s，末段平均支撑力 9.8100 N。4 个离线测试和 4.5 发行包里 2 个上游仿真上下文测试通过。6.3 二进制匹配运行及传感器和桥接用例待验证。 |
| [P102](../analysis/P102/status.md) | cyberbotics/webots | 稀疏检出 | 通过 | 通过 | R2025a/Xvfb 软件渲染通过。官方位置传感器样例将同版物理 PROTO 映射为本地资源后采集到 396 帧，运动学差速车通过 190 帧里程计和固定噪声核验，6 个离线用例通过。 1 项上游 Supervisor API 回归报告通过，缩放字段写入有空值诊断。 |
| [P103](../analysis/P103/status.md) | gazebosim/gz-sim | 稀疏检出 | 通过 | 通过 | Harmonic 8.16.0 标签与运行库配对。官方 SDF、Humble 仿真时钟/TF 和停车实验通过，7 个离线用例通过。同版上游源码的 2 个差速坐标系 GTest 通过。 |
| [P104](../analysis/P104/status.md) | RobotLocomotion/drake | 稀疏检出 | 通过 | 通过 | Drake v1.51.1 固定发行源码稀疏检出，CPU 官方摆杆样例和六项上游测试通过。SDK 对照角度误差 6.31e-5 rad，AutoDiff 与解析梯度一致，OSQP 有界力矩解为 0.2 N·m。 |
| [P105](../analysis/P105/status.md) | bulletphysics/bullet3 | 稀疏检出 | 通过 | 通过 | PyBullet 3.2.7 官方 Jacobian 示例和合成 DIRECT 球面接触、单轴关节通过。静止法向力 9.81 N，越界查询被拒绝。独立缓存按固定 Git 源码编译 Test_Collision，CTest 1 项及内部 GoogleTest 5 项均通过。 |
| [P106](../analysis/P106/status.md) | haosulab/SAPIEN | 稀疏检出 | 通过 | 通过 | SAPIEN 3.0.3 原版离屏示例用 Mesa llvmpipe 生成 128×128 RGB，六项 CPU 上游单测通过。课程滑轨十组目标最大误差 0.471 mm，落地球心高 0.05 m，RGB-D 内外参与合成几何一致，越界输入按预期拒绝。 |
| [P107](../analysis/P107/status.md) | mani-skill/ManiSkill | 稀疏检出 | 通过 | 通过 | 固定源码 PickCube 随机动作在 CPU 跑完 50 步，课程状态恢复、离屏 RGB-D 和 19 项原版测试通过。独立 NumPy 1.26.4 环境的官方规划在第 74 步满足摆放条件，超过默认 50 步时限，HDF5 动作和状态已回读。 |
| [P108](../analysis/P108/status.md) | ARISE-Initiative/robosuite | 稀疏检出 | 通过 | 通过 | Robosuite v1.5.0 的公开 PickPlaceCan 运行 6 步，7 维动作，0.30 s。课程状态回放最大绝对差 2.75 × 10⁻¹³，畸形维度被拒绝。固定检出与 v1.5.0 共用的原版 Lift 回放脚本通过 100 步逐元素精确比较。离线六项通过。 |
| [P109](../analysis/P109/status.md) | robocasa/robocasa | 稀疏检出 | 通过 | 通过 | RoboCasa v0.2 的公开 OpenDrawer 在本机对应资产上运行 6 步，12 维动作，0.30 s。关闭默认初始化噪声后同种子短回合关节位置误差为零。原版测试加载单个白色水槽 MJCF，报告 0.0461 s。离线五项通过。 |
| [P110](../analysis/P110/status.md) | Lifelong-Robot-Learning/LIBERO | 稀疏检出 | 待执行 | 待执行 | 待执行 |
| [P111](../analysis/P111/status.md) | Farama-Foundation/Gymnasium-Robotics | 稀疏检出 | 通过 | 通过 | Gymnasium-Robotics 1.4.3 的 FetchReach-v4 原版环境实跑 50 步。课程终点误差 0.523 mm，同种子指标一致，所选上游 8 项测试通过。 |
| [P112](../analysis/P112/status.md) | erwincoumans/motion_imitation | 稀疏检出 | 待执行 | 待执行 | 待执行 |
| [P113](../analysis/P113/status.md) | chengxuxin/extreme-parkour | 稀疏检出 | 受阻 | 待执行 | 极限跑酷 的本机探针确认独立 Isaac Gym 尚未部署。README 所需的正式仿真与测试等待许可和兼容环境。 |
| [P114](../analysis/P114/status.md) | stack-of-tasks/pinocchio | 稀疏检出 | 通过 | 通过 | Pinocchio 4.1.0 的原版六轴示例和 8 项上游绑定测试通过。16 组 RNEA/ABA 最大加速度残差 4.885e-15，质量矩阵均为正定。 |
| [P115](../analysis/P115/status.md) | loco-3d/crocoddyl | 稀疏检出 | 通过 | 通过 | Crocoddyl v3.2.1 LQR 基准含 100 个节点和 5 次 FDDP 求解，上游选例 2 项通过。课程离散方程、终态与复跑一致性均通过。devel 有新的绑定接口待配套二进制。 |
| [P116](../analysis/P116/status.md) | iit-DLSLab/Quadruped-PyMPC | 稀疏检出 | 待执行 | 待执行 | 待执行 |
| [P117](../analysis/P117/status.md) | silvery107/rl-mpc-locomotion | 稀疏检出 | 受阻 | 待执行 | RL-MPC Aliengo 的本机探针确认独立 Isaac Gym 尚未部署。README 所需的正式仿真与测试等待许可和兼容环境。 |
| [P145](../analysis/P145/status.md) | ShuoYangRobotics/Cerberus | 稀疏检出 | 待执行 | 待执行 | 待执行 |
| [P118](../analysis/P118/status.md) | leggedrobotics/elevation_mapping_cupy | 稀疏检出 | 待执行 | 待执行 | 待执行 |
| [P119](../analysis/P119/status.md) | ZiwenZhuang/parkour | 稀疏检出 | 受阻 | 待执行 | parkour 的本机探针确认独立 Isaac Gym 尚未部署。README 所需的正式仿真与测试等待许可和兼容环境。 |
| [P146](../analysis/P146/status.md) | leggedrobotics/wild_visual_navigation | 稀疏检出 | 待执行 | 待执行 | 待执行 |
| [P120](../analysis/P120/status.md) | open-dynamic-robot-initiative/open_robot_actuator_hardware | 稀疏检出 | 待执行 | 待执行 | 待执行 |
| [P121](../analysis/P121/status.md) | mjbots/moteus | 稀疏检出 | 待执行 | 待执行 | 待执行 |
| [P122](../analysis/P122/status.md) | odriverobotics/ODrive | 稀疏检出 | 待执行 | 待执行 | 待执行 |
| [P147](../analysis/P147/status.md) | simplefoc/Arduino-FOC | 稀疏检出 | 待执行 | 待执行 | 待执行 |
| [P123](../analysis/P123/status.md) | PetoiCamp/OpenCatEsp32-Quadruped-Robot | 完整浅检出 | 待执行 | 待执行 | 待执行 |
| [P124](../analysis/P124/status.md) | mangdangroboticsclub/minipupper | 稀疏检出 | 待执行 | 待执行 | 待执行 |
| [P150](../analysis/P150/status.md) | Nate711/pupperv3-monorepo | 稀疏检出 | 待执行 | 待执行 | 待执行 |
| [P125](../analysis/P125/status.md) | mike4192/spotMicro | 稀疏检出 | 待执行 | 待执行 | 待执行 |
| [P126](../analysis/P126/status.md) | chvmp/champ | 稀疏检出 | 通过 | 无独立测试 | 原版 CHAMP ROS 1 控制节点在隔离 Jammy 容器上使用官方 URDF 和配置，0.16 m/s 合成速度产生两种对角支撑相位及 12 路关节目标，停止后的关节残差为 0。4 个离线模型测试、4 个 libchamp 运动学与步态测试通过。默认源码的状态估计全量编译及 Gazebo、ROS 2 Humble 路线待独立验证。 |
| [P127](../analysis/P127/status.md) | mit-biomimetics/Cheetah-Software | 完整浅检出 | 待执行 | 待执行 | 待执行 |
| [P128](../analysis/P128/status.md) | leggedrobotics/ocs2 | 稀疏检出 | 待执行 | 待执行 | 待执行 |
| [P129](../analysis/P129/status.md) | OpenQuadruped/spot_mini_mini | 稀疏检出 | 通过 | 无独立测试 | 原 Spot 类和固定 URDF 在 PyBullet DIRECT 运行站姿 100 步，12 路仿真电机、末态 4 个接触，重复基座高度误差 0。 |
| [P130](../analysis/P130/status.md) | unitreerobotics/unitree_mujoco | 稀疏检出 | 通过 | 通过 | GO2 与 G1 两份默认官方场景各完成 100 个 CPU 物理步并分别核对 12/29 路执行器，4 个离线用例通过。原版 Go2Bridge/G1Bridge 在独立回环用真实 DDS 验证 0.125 N·m 虚拟命令及关节状态，最大回读绝对误差低于 1.3e-7。原版 Python 示例跨进程读取虚拟位置与 IMU，发送的 12 路命令均在同一回环由 Go2Bridge 接收。 |
| [P131](../analysis/P131/status.md) | leggedrobotics/rsl_rl | 完整浅检出 | 通过 | 通过 | RSL-RL 6.1.0 固定源码在 CPU 完成 PPO 官方学习夹具 5 项，全套 297 项通过、12 项跳过，存储测试 42 项。课程两轮学习的同种子参数差为 0。 |
| [P148](../analysis/P148/status.md) | Improbable-AI/walk-these-ways | 稀疏检出 | 受阻 | 待执行 | Walk These Ways 的本机探针确认独立 Isaac Gym 尚未部署。README 所需的正式仿真与测试等待许可和兼容环境。 |
| [P132](../analysis/P132/status.md) | robotmcp/ros-mcp-server | 稀疏检出 | 通过 | 通过 | 固定 ROS MCP 3.1.2 通过 Humble 2.0.8 rosbridge 的隔离 stdio 验证，读取 4 个节点、1 个合成诊断话题和递增序号。拒绝 3 项越界调用。原单测 12 项通过，原集成测试逻辑在替代 Docker 的隔离启动 fixture 上通过 10 项。课程离线六项通过。 |
| [P133](../analysis/P133/status.md) | nasa-jpl/rosa | 稀疏检出 | 通过 | 通过 | 固定 ROSA 1.0.11 通过 Humble CLI 查询虚拟传感器的节点、接口和发布者，读取 21.75 °C。原 ROSA 执行器通过本地脚本模型跑通三项只读调用，拒绝未注册的发布工具。上游测试 95 通过，1 跳过，2 未选，独立离线七项通过。 |
| [P134](../analysis/P134/status.md) | RobotecAI/rai | 稀疏检出 | 待执行 | 待执行 | 待执行 |
| [P135](../analysis/P135/status.md) | AI4ROS/llama_ros | 稀疏检出 | 待执行 | 待执行 | 待执行 |
| [P136](../analysis/P136/status.md) | dimensionalOS/dimos | 稀疏检出 | 待执行 | 待执行 | 待执行 |
| [P137](../analysis/P137/status.md) | OpenMind/OM1 | 稀疏检出 | 待执行 | 待执行 | 待执行 |
| [P138](../analysis/P138/status.md) | Physical-Intelligence/openpi | 稀疏检出 | 待执行 | 待执行 | 待执行 |
| [P139](../analysis/P139/status.md) | neka-nat/freecad-mcp | 稀疏检出 | 待执行 | 待执行 | 待执行 |
| [P140](../analysis/P140/status.md) | mixelpixx/KiCAD-MCP-Server | 完整浅检出 | 待执行 | 待执行 | 待执行 |
| [P149](../analysis/P149/status.md) | jhacksman/OpenSCAD-MCP-Server | 完整浅检出 | 通过 | 通过 | 本机 OpenSCAD 2021.01 的 MCP 实际生成 2×3×4 mm 模型及四视图。三角面 12、体积 24 mm³。原版上游测试 61 项全部通过。 |
| [P141](../analysis/P141/status.md) | ahujasid/mcp-for-blender | 完整浅检出 | 待执行 | 待执行 | 待执行 |
| [P142](../analysis/P142/status.md) | huggingface/lerobot | 稀疏检出 | 待执行 | 待执行 | 待执行 |
| [P143](../analysis/P143/status.md) | openvla/openvla | 完整浅检出 | 待执行 | 待执行 | 待执行 |
| [P144](../analysis/P144/status.md) | omni-mcp/isaac-sim-mcp | 稀疏检出 | 待执行 | 待执行 | 待执行 |
