# 增量项目验收

2026-12-30T14:45:50+08:00

64 条原始记录，55 个新增，7 条复用原项目，2 条组内复用，0 条待核验。

完整浅检出 7 个，稀疏检出 48 个，满足当前项目全部阶段的有 6 个。

静态源码检查通过 53 个，解析失败 2 个。

| 阶段 | 通过 | 受阻 | 失败 | 待执行 | 无独立测试 | 证据有误 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 源码检出 | 55 | 0 | 0 | 0 | 0 | 0 |
| 环境 | 6 | 0 | 0 | 49 | 0 | 0 |
| 源码分析 | 6 | 0 | 0 | 49 | 0 | 0 |
| 离线实验 | 6 | 0 | 0 | 49 | 0 | 0 |
| 官方案例 | 6 | 0 | 0 | 49 | 0 | 0 |
| 上游测试 | 6 | 0 | 0 | 49 | 0 | 0 |
| 课程自动化 | 6 | 0 | 0 | 49 | 0 | 0 |

[64 周路线](../docs/64周学习路线.md) · [原始记录对照](../inventory/cross_reference.md)

| 项目 | 仓库 | 检出 | 官方案例 | 上游测试 | 实测或阻塞 |
| --- | --- | --- | --- | --- | --- |
| [P096](../analysis/P096/status.md) | google-deepmind/mujoco | 稀疏检出 | 通过 | 通过 | MuJoCo 4.2.0 在 CPU 上完成官方 humanoid 的 50 步、自由落体接触、Euler 与 RK4 能量对照和 MJCF/URDF 等价验证。上游 8 项，离线 4 项，真实契约 4 项及 C++ 对照通过。审计稀疏检出 160/2553 条路径。 |
| [P097](../analysis/P097/status.md) | google-deepmind/mujoco_warp | 稀疏检出 | 待执行 | 待执行 | 待执行 |
| [P098](../analysis/P098/status.md) | google-deepmind/dm_control | 稀疏检出 | 通过 | 通过 | dm_control 1.0.54 与 MuJoCo 4.2.0 在 CPU 上完成官方 cartpole/balance 的 20 步，同种子逐样本一致。上游 4 项、离线 3 项、真实契约 2 项通过。审计稀疏检出 160/2483 条路径。 |
| [P099](../analysis/P099/status.md) | Genesis-Embodied-AI/genesis-world | 稀疏检出 | 待执行 | 待执行 | 待执行 |
| [P100](../analysis/P100/status.md) | newton-physics/newton | 稀疏检出 | 待执行 | 待执行 | 待执行 |
| [P101](../analysis/P101/status.md) | isaac-sim/IsaacSim | 稀疏检出 | 待执行 | 待执行 | 待执行 |
| [P102](../analysis/P102/status.md) | cyberbotics/webots | 稀疏检出 | 通过 | 通过 | R2025a/Xvfb 软件渲染通过。官方位置传感器样例将同版物理 PROTO 映射为本地资源后采集到 396 帧，运动学差速车通过 190 帧里程计和固定噪声核验，6 个离线用例通过。 1 项上游 Supervisor API 回归报告通过，缩放字段写入有空值诊断。 |
| [P103](../analysis/P103/status.md) | gazebosim/gz-sim | 稀疏检出 | 通过 | 通过 | Harmonic 8.16.0 标签与运行库配对。官方 SDF、Humble 仿真时钟/TF 和停车实验通过，7 个离线用例通过。同版上游源码的 2 个差速坐标系 GTest 通过。 |
| [P104](../analysis/P104/status.md) | RobotLocomotion/drake | 稀疏检出 | 通过 | 通过 | Drake v1.51.1 固定发行源码稀疏检出，CPU 官方摆杆样例和六项上游测试通过。SDK 对照角度误差 6.31e-5 rad，AutoDiff 与解析梯度一致，OSQP 有界力矩解为 0.2 N·m。 |
| [P105](../analysis/P105/status.md) | bulletphysics/bullet3 | 稀疏检出 | 通过 | 通过 | PyBullet 3.2.7 官方 Jacobian 示例和合成 DIRECT 球面接触、单轴关节通过。静止法向力 9.81 N，越界查询被拒绝。独立缓存按固定 Git 源码编译 Test_Collision，CTest 1 项及内部 GoogleTest 5 项均通过。 |
| [P106](../analysis/P106/status.md) | haosulab/SAPIEN | 稀疏检出 | 待执行 | 待执行 | 待执行 |
| [P107](../analysis/P107/status.md) | mani-skill/ManiSkill | 稀疏检出 | 待执行 | 待执行 | 待执行 |
| [P108](../analysis/P108/status.md) | ARISE-Initiative/robosuite | 稀疏检出 | 待执行 | 待执行 | 待执行 |
| [P109](../analysis/P109/status.md) | robocasa/robocasa | 稀疏检出 | 待执行 | 待执行 | 待执行 |
| [P110](../analysis/P110/status.md) | Lifelong-Robot-Learning/LIBERO | 稀疏检出 | 待执行 | 待执行 | 待执行 |
| [P111](../analysis/P111/status.md) | Farama-Foundation/Gymnasium-Robotics | 稀疏检出 | 待执行 | 待执行 | 待执行 |
| [P112](../analysis/P112/status.md) | erwincoumans/motion_imitation | 稀疏检出 | 待执行 | 待执行 | 待执行 |
| [P113](../analysis/P113/status.md) | chengxuxin/extreme-parkour | 稀疏检出 | 待执行 | 待执行 | 待执行 |
| [P114](../analysis/P114/status.md) | stack-of-tasks/pinocchio | 稀疏检出 | 待执行 | 待执行 | 待执行 |
| [P115](../analysis/P115/status.md) | loco-3d/crocoddyl | 稀疏检出 | 待执行 | 待执行 | 待执行 |
| [P116](../analysis/P116/status.md) | iit-DLSLab/Quadruped-PyMPC | 稀疏检出 | 待执行 | 待执行 | 待执行 |
| [P117](../analysis/P117/status.md) | silvery107/rl-mpc-locomotion | 稀疏检出 | 待执行 | 待执行 | 待执行 |
| [P145](../analysis/P145/status.md) | ShuoYangRobotics/Cerberus | 稀疏检出 | 待执行 | 待执行 | 待执行 |
| [P118](../analysis/P118/status.md) | leggedrobotics/elevation_mapping_cupy | 稀疏检出 | 待执行 | 待执行 | 待执行 |
| [P119](../analysis/P119/status.md) | ZiwenZhuang/parkour | 稀疏检出 | 待执行 | 待执行 | 待执行 |
| [P146](../analysis/P146/status.md) | leggedrobotics/wild_visual_navigation | 稀疏检出 | 待执行 | 待执行 | 待执行 |
| [P120](../analysis/P120/status.md) | open-dynamic-robot-initiative/open_robot_actuator_hardware | 稀疏检出 | 待执行 | 待执行 | 待执行 |
| [P121](../analysis/P121/status.md) | mjbots/moteus | 稀疏检出 | 待执行 | 待执行 | 待执行 |
| [P122](../analysis/P122/status.md) | odriverobotics/ODrive | 稀疏检出 | 待执行 | 待执行 | 待执行 |
| [P147](../analysis/P147/status.md) | simplefoc/Arduino-FOC | 稀疏检出 | 待执行 | 待执行 | 待执行 |
| [P123](../analysis/P123/status.md) | PetoiCamp/OpenCatEsp32-Quadruped-Robot | 完整浅检出 | 待执行 | 待执行 | 待执行 |
| [P124](../analysis/P124/status.md) | mangdangroboticsclub/minipupper | 稀疏检出 | 待执行 | 待执行 | 待执行 |
| [P150](../analysis/P150/status.md) | Nate711/pupperv3-monorepo | 稀疏检出 | 待执行 | 待执行 | 待执行 |
| [P125](../analysis/P125/status.md) | mike4192/spotMicro | 稀疏检出 | 待执行 | 待执行 | 待执行 |
| [P126](../analysis/P126/status.md) | chvmp/champ | 稀疏检出 | 待执行 | 待执行 | 待执行 |
| [P127](../analysis/P127/status.md) | mit-biomimetics/Cheetah-Software | 完整浅检出 | 待执行 | 待执行 | 待执行 |
| [P128](../analysis/P128/status.md) | leggedrobotics/ocs2 | 稀疏检出 | 待执行 | 待执行 | 待执行 |
| [P129](../analysis/P129/status.md) | OpenQuadruped/spot_mini_mini | 稀疏检出 | 待执行 | 待执行 | 待执行 |
| [P130](../analysis/P130/status.md) | unitreerobotics/unitree_mujoco | 稀疏检出 | 待执行 | 待执行 | 待执行 |
| [P131](../analysis/P131/status.md) | leggedrobotics/rsl_rl | 完整浅检出 | 待执行 | 待执行 | 待执行 |
| [P148](../analysis/P148/status.md) | Improbable-AI/walk-these-ways | 稀疏检出 | 待执行 | 待执行 | 待执行 |
| [P132](../analysis/P132/status.md) | robotmcp/ros-mcp-server | 稀疏检出 | 待执行 | 待执行 | 待执行 |
| [P133](../analysis/P133/status.md) | nasa-jpl/rosa | 稀疏检出 | 待执行 | 待执行 | 待执行 |
| [P134](../analysis/P134/status.md) | RobotecAI/rai | 稀疏检出 | 待执行 | 待执行 | 待执行 |
| [P135](../analysis/P135/status.md) | AI4ROS/llama_ros | 稀疏检出 | 待执行 | 待执行 | 待执行 |
| [P136](../analysis/P136/status.md) | dimensionalOS/dimos | 稀疏检出 | 待执行 | 待执行 | 待执行 |
| [P137](../analysis/P137/status.md) | OpenMind/OM1 | 稀疏检出 | 待执行 | 待执行 | 待执行 |
| [P138](../analysis/P138/status.md) | Physical-Intelligence/openpi | 稀疏检出 | 待执行 | 待执行 | 待执行 |
| [P139](../analysis/P139/status.md) | neka-nat/freecad-mcp | 稀疏检出 | 待执行 | 待执行 | 待执行 |
| [P140](../analysis/P140/status.md) | mixelpixx/KiCAD-MCP-Server | 完整浅检出 | 待执行 | 待执行 | 待执行 |
| [P149](../analysis/P149/status.md) | jhacksman/OpenSCAD-MCP-Server | 完整浅检出 | 待执行 | 待执行 | 待执行 |
| [P141](../analysis/P141/status.md) | ahujasid/mcp-for-blender | 完整浅检出 | 待执行 | 待执行 | 待执行 |
| [P142](../analysis/P142/status.md) | huggingface/lerobot | 稀疏检出 | 待执行 | 待执行 | 待执行 |
| [P143](../analysis/P143/status.md) | openvla/openvla | 完整浅检出 | 待执行 | 待执行 | 待执行 |
| [P144](../analysis/P144/status.md) | omni-mcp/isaac-sim-mcp | 稀疏检出 | 待执行 | 待执行 | 待执行 |
