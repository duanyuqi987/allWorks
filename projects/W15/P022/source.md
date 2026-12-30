# P022 Humanoid-Gym 源码分析

官方 XBot-L Sim2Sim 调用链为 `sim2sim.py` → `XBotLCfg` 及作者 TorchScript → MuJoCo 物理模型 → IMU 和关节观察 → 历史堆叠 → 动作缩放和 PD 限幅。上游脚本通过 `--terrain` 选择两份 MJCF，本轮运行默认平地。[CLI 与配置](https://github.com/roboterax/humanoid-gym/blob/ae46e201c85a2b17e7f2cea59a441dae7ea88a8f/humanoid/scripts/sim2sim.py#L167)

- XBot-L 训练与部署复用 15 帧历史，每帧 47 维，形成 705 维接口。部署仅向 12 个下肢执行器施力。角度、速度和力矩分别按 rad、rad/s、N·m 解释。[观察配置](https://github.com/roboterax/humanoid-gym/blob/ae46e201c85a2b17e7f2cea59a441dae7ea88a8f/humanoid/envs/custom/humanoid_config.py#L38) · [观察编码](https://github.com/roboterax/humanoid-gym/blob/ae46e201c85a2b17e7f2cea59a441dae7ea88a8f/humanoid/scripts/sim2sim.py#L121)
- IMU 四元数从 MuJoCo 的 wxyz 转成 SciPy 接口的 xyzw。线速度和重力向量投影到机身坐标。MJCF 基座初始世界高度 0.88 m，前 3 个广义位置是相对于模型基座原点的滑动位移。[观测转换](https://github.com/roboterax/humanoid-gym/blob/ae46e201c85a2b17e7f2cea59a441dae7ea88a8f/humanoid/scripts/sim2sim.py#L70) · [MJCF 基座](https://github.com/roboterax/humanoid-gym/blob/ae46e201c85a2b17e7f2cea59a441dae7ea88a8f/resources/robots/XBot/mjcf/XBot-L.xml#L159)
- 2.3.6 物理步长为 1 ms，策略每 10 步更新一次。动作输出转为位置目标，PD 结果按关节限幅再写入 `data.ctrl`。[PD 和限幅](https://github.com/roboterax/humanoid-gym/blob/ae46e201c85a2b17e7f2cea59a441dae7ea88a8f/humanoid/scripts/sim2sim.py#L144) · [节拍和力矩参数](https://github.com/roboterax/humanoid-gym/blob/ae46e201c85a2b17e7f2cea59a441dae7ea88a8f/humanoid/scripts/sim2sim.py#L184)
- 原仓库用官方脚本验收这条路径，未包含独立测试套件。课程测试验证单位姿态、零误差 PD、705 到 12 的推理接口和单维缺失时的报错。
