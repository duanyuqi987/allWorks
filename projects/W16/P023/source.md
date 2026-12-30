# P023 HumanoidBench 源码学习记录

锁定提交 `cb1189039151c8aadaaa987b442da54383c87fab`，示例使用 H1 带手版本的行走任务和 MuJoCo 3.1.6。

1. 包初始化将机器人和任务组合注册到 Gymnasium。H1 使用位置控制，任务条目给出回合最大步数。[环境注册](https://github.com/carlosferrazza/humanoid-bench/blob/cb1189039151c8aadaaa987b442da54383c87fab/humanoid_bench/__init__.py#L5)
2. HumanoidEnv 根据机器人、控制和任务解析 MJCF，按任务步频创建 MuJoCo 实例。reset_model 从指定关键帧重置，对广义位置加入由环境随机数生成器控制的小扰动。[模型载入](https://github.com/carlosferrazza/humanoid-bench/blob/cb1189039151c8aadaaa987b442da54383c87fab/humanoid_bench/env.py#L114) · [重置](https://github.com/carlosferrazza/humanoid-bench/blob/cb1189039151c8aadaaa987b442da54383c87fab/humanoid_bench/env.py#L229)
3. Task.step 把归一化动作映射到执行器范围，推进指定子步数，再读取观察、奖励和终止。环境注册的 TimeLimit 单独补充截断标记。[步进](https://github.com/carlosferrazza/humanoid-bench/blob/cb1189039151c8aadaaa987b442da54383c87fab/humanoid_bench/tasks.py#L55)
4. 官方测试脚本断言观察形状并运行环境。课程在进程侧给预览设置 32 帧预算，再用定种子独立回归有限值、相机输出和第 2 步截断。[上游测试入口](https://github.com/carlosferrazza/humanoid-bench/blob/cb1189039151c8aadaaa987b442da54383c87fab/humanoid_bench/test_env.py#L29)
