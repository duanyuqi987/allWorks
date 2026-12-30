# W19 P029 HOVER 源码分析

固定提交 `8088f6cfb42a8f307dc614735197796a86ce8490`。本地走 H1 的 MuJoCo 位置控制示例。训练路径使用 Isaac Lab 学习教师控制器并蒸馏学生。H1 CPU 仿真在同一运行接口中接受位置指令或已训练学生输出。[上游源码](https://github.com/NVlabs/HOVER/tree/8088f6cfb42a8f307dc614735197796a86ce8490)

| 源码位置 | 实际输入输出 |
| --- | --- |
| `neural_wbc/inference_env/scripts/mujoco_viewer_player.py:32,45` | 官方示例用具名关节构造 19 维位置张量并调用 `DeploymentPlayer(demo_mode=True)`。脚本循环从模拟器取观测，再将位置张量交给 `play_once()`。 [官方入口](https://github.com/NVlabs/HOVER/blob/8088f6cfb42a8f307dc614735197796a86ce8490/neural_wbc/inference_env/scripts/mujoco_viewer_player.py#L45) |
| `neural_wbc/inference_env/inference_env/deployment_player.py:41,99` 与 `neural_wbc/core/neural_wbc/core/reference_motion.py:81` | 播放器建环境。训练策略分支在初始化时加载学生 checkpoint。示例分支直接用外部动作，但同样构造 `ReferenceMotionManager`，该对象从 H1 骨架与动作读出参考根姿态、19 关节状态及扩展链接。 [播放器](https://github.com/NVlabs/HOVER/blob/8088f6cfb42a8f307dc614735197796a86ce8490/neural_wbc/inference_env/inference_env/deployment_player.py#L41) [参考管理](https://github.com/NVlabs/HOVER/blob/8088f6cfb42a8f307dc614735197796a86ce8490/neural_wbc/core/neural_wbc/core/reference_motion.py#L81) |
| `neural_wbc/inference_env/inference_env/neural_wbc_env.py:238,292,410` | 环境先处理位置动作和延迟队列，每步在 4 个物理子步反复计算 PD 并施加力矩上限，随后更新观察和终止标志。 [策略周期](https://github.com/NVlabs/HOVER/blob/8088f6cfb42a8f307dc614735197796a86ce8490/neural_wbc/inference_env/inference_env/neural_wbc_env.py#L238) |
| `neural_wbc/mujoco_wrapper/mujoco_wrapper/mujoco_simulator.py:221` | `WBCMujoco.step()` 对动作形状作显式检查，然后更新 `MjData.ctrl` 并执行 `mj_step`。课程断言用该入口校验拒绝 18 通道时物理计时保持为零。 [MuJoCo 执行边界](https://github.com/NVlabs/HOVER/blob/8088f6cfb42a8f307dc614735197796a86ce8490/neural_wbc/mujoco_wrapper/mujoco_wrapper/mujoco_simulator.py#L221) |
