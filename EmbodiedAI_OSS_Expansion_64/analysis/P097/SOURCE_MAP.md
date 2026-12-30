# P097 MuJoCo Warp 源码分析

源码锁定 `f2d09aeae2b6350805e04937d64735ff13b1d26c`。上游 Python 包的版本字段为 `4.2.0`。最初稀疏检出没有物化反向算子的包，补齐同一提交的仿真实现和测试资源后，从当前工作树导入。 [上游树](https://github.com/google-deepmind/mujoco_warp/tree/f2d09aeae2b6350805e04937d64735ff13b1d26c)

- `put_model` 将原生 MuJoCo 模型转为 Warp 模型。 `put_data` 设定批次世界数并转换原生初始状态。 [模型与状态转换](https://github.com/google-deepmind/mujoco_warp/blob/f2d09aeae2b6350805e04937d64735ff13b1d26c/mujoco_warp/_src/io.py#L3999)
- `step` 以同一 `Model` 批量更新不同世界的位姿、速度和约束。CPU 与 CUDA 使用相同的公开入口，通过 Warp 设备上下文选择后端。 [前向步进](https://github.com/google-deepmind/mujoco_warp/blob/f2d09aeae2b6350805e04937d64735ff13b1d26c/mujoco_warp/_src/forward.py#L4993)
- 原版 `testspeed` 接受 MJCF、批次大小和步数，可输出收敛数与实际求解器统计。课程使用上游无网格摆杆以验证相同输入在不同后端上的结果。 [公开基准入口](https://github.com/google-deepmind/mujoco_warp/blob/f2d09aeae2b6350805e04937d64735ff13b1d26c/mujoco_warp/testspeed.py)
