# P021 Unitree RL Gym 源码分析

官方 G1 仿真链为 `g1.yaml` → `MjModel` 和作者 TorchScript → 关节及基座状态 → 策略 → PD 力矩 → `mj_step`。课程使用原脚本的主入口及调度代码。[参数](https://github.com/unitreerobotics/unitree_rl_gym/blob/276801e46c5d433564f24658bac64f254b7d2d4b/deploy/deploy_mujoco/configs/g1.yaml#L2) · [加载](https://github.com/unitreerobotics/unitree_rl_gym/blob/276801e46c5d433564f24658bac64f254b7d2d4b/deploy/deploy_mujoco/deploy_mujoco.py#L71)

- 配置步长为 2 ms，控制降频 10，策略周期为 20 ms。独立施力环在每个物理步根据目标关节位置和速度误差更新扭矩，单位 N·m。[PD 函数](https://github.com/unitreerobotics/unitree_rl_gym/blob/276801e46c5d433564f24658bac64f254b7d2d4b/deploy/deploy_mujoco/deploy_mujoco.py#L26) · [物理步](https://github.com/unitreerobotics/unitree_rl_gym/blob/276801e46c5d433564f24658bac64f254b7d2d4b/deploy/deploy_mujoco/deploy_mujoco.py#L82)
- 输入为 47 维，包含机身角速度、由 wxyz 四元数反算的重力方向、速度指令、相对默认关节角度、关节速度、上一次动作和相位。策略输出 12 维，乘动作比例后加默认关节角作为位置目标。[重力投影](https://github.com/unitreerobotics/unitree_rl_gym/blob/276801e46c5d433564f24658bac64f254b7d2d4b/deploy/deploy_mujoco/deploy_mujoco.py#L11) · [观测与动作](https://github.com/unitreerobotics/unitree_rl_gym/blob/276801e46c5d433564f24658bac64f254b7d2d4b/deploy/deploy_mujoco/deploy_mujoco.py#L91)
- 锁定版的 Sim2Sim 路径由官方示例提供运行验证。课程另对静止姿态和零 PD 误差、47 到 12 的模型输入输出及缩短为 46 时的异常执行测试。案例使用 G1 当前 YAML 的平地资产和同目录作者模型。[官方示例](https://github.com/unitreerobotics/unitree_rl_gym/blob/276801e46c5d433564f24658bac64f254b7d2d4b/README.md#L93)
