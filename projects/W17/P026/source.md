# P026 PHC 源码分析

运行入口 `run_hydra.py` 将配置、环境、动作参考和 checkpoint 交给 Isaac Gym 与 RL Games。任务工厂选择 PHC 模仿及恢复任务；在每一步，参考身体状态进入观察、奖励和终止检测。[配置入口](https://github.com/ZhengyiLuo/PHC/blob/846988d433ce1f341e85ac6fbd2cd51911bb3341/phc/run_hydra.py#L264) · [任务工厂](https://github.com/ZhengyiLuo/PHC/blob/846988d433ce1f341e85ac6fbd2cd51911bb3341/phc/utils/parse_task.py#L50)

- `compute_imitation_reward` 对身体位置、旋转、线速度和角速度分别评分，按配置权重求和。坐标采用 Z 向上的训练约定，身体长度与平移为米。[模仿奖励](https://github.com/ZhengyiLuo/PHC/blob/846988d433ce1f341e85ac6fbd2cd51911bb3341/phc/env/tasks/humanoid_im.py#L1524)
- `compute_humanoid_im_reset` 对超过参考身体误差阈值的环境加终止标记，前两步存在保护。到时可以重置而不被标为跟踪失败。恢复任务用独立计数器暂时抑制终止。[终止](https://github.com/ZhengyiLuo/PHC/blob/846988d433ce1f341e85ac6fbd2cd51911bb3341/phc/env/tasks/humanoid_im.py#L1581) · [恢复计数](https://github.com/ZhengyiLuo/PHC/blob/846988d433ce1f341e85ac6fbd2cd51911bb3341/phc/env/tasks/humanoid_im_getup.py#L203)
- 上游 PoseLib 测试以旋转及逆旋转保持向量为断言。课程从上游文件原样读取两个无运行时依赖的函数体，通过 CPU 张量分别验证超时、误差、初始保护和奖励限幅。[上游旋转测试](https://github.com/ZhengyiLuo/PHC/blob/846988d433ce1f341e85ac6fbd2cd51911bb3341/poselib/poselib/core/tests/test_rotation.py)
