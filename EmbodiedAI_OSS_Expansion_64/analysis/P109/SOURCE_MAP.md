# P109 源码路径

源码分析基于固定提交 `8471065f52d088a0070d310c0d6ed599d099089e`。课程运行基于 `v0.2`，两版抽屉任务实现目录分别为 `atomic/` 和 `single_stage/`。

| 路径 | 观察点 |
| --- | --- |
| [Gymnasium 入口](https://github.com/robocasa/robocasa/blob/8471065f52d088a0070d310c0d6ed599d099089e/README.md#L72-L91) 和 [封装 reset/step](https://github.com/robocasa/robocasa/blob/8471065f52d088a0070d310c0d6ed599d099089e/robocasa/wrappers/gym_wrapper.py#L342-L385) | 文档示例使用按任务命名的 Gymnasium 环境。封装转换任务动作、机器人观测及终止字段。 |
| [任务注册](https://github.com/robocasa/robocasa/blob/8471065f52d088a0070d310c0d6ed599d099089e/robocasa/environments/kitchen/kitchen.py#L57-L75) | Kitchen 环境元类注册具体的原子任务或复合任务。 |
| [`Kitchen._load_model`](https://github.com/robocasa/robocasa/blob/8471065f52d088a0070d310c0d6ed599d099089e/robocasa/environments/kitchen/kitchen.py#L643-L762) | 组合场景布局、风格、母场景固定设施、机械臂和物体，并采样初始摆放。 |
| [场景重置](https://github.com/robocasa/robocasa/blob/8471065f52d088a0070d310c0d6ed599d099089e/robocasa/environments/kitchen/kitchen.py#L1095-L1151) 和 [回合元数据](https://github.com/robocasa/robocasa/blob/8471065f52d088a0070d310c0d6ed599d099089e/robocasa/environments/kitchen/kitchen.py#L1167-L1215) | 重置时初始化设施与物体状态，元数据提供布局、风格和任务的复现字段。 |
| [`OpenDrawer` 与开度阈值](https://github.com/robocasa/robocasa/blob/8471065f52d088a0070d310c0d6ed599d099089e/robocasa/environments/kitchen/atomic/kitchen_drawer.py#L172-L201) | 抽屉滑动关节的归一化开度必须达到 0.95，开抽屉才算成功。 |
| [v0.2 抽屉任务](https://github.com/robocasa/robocasa/blob/756598a5be52e052339bb2d957426e39015c2afb/robocasa/environments/kitchen/single_stage/kitchen_drawer.py#L76-L103) | 本次使用旧版注册的 `OpenDrawer`。开抽屉从闭合状态初始化，语言指令包含目标抽屉方向。 |

固定树中 `atomic/kitchen_drawer.py` 通过公开源码补读，Git blob 校验为 `8d110d59941c73bc7885e747e07ba4b202db5042`。实跑读取 [v0.2 成功判定](https://github.com/robocasa/robocasa/blob/756598a5be52e052339bb2d957426e39015c2afb/robocasa/environments/kitchen/single_stage/kitchen_drawer.py#L162-L191)。[旧版物体加载](https://github.com/robocasa/robocasa/blob/756598a5be52e052339bb2d957426e39015c2afb/robocasa/models/objects/objects.py#L50-L77) 会在资产旁创建临时 MJCF，复跑脚本将这些临时写入定向至单次运行覆盖层。

[稀疏检出及静态解析范围](SOURCE_INDEX.md) · [运行实现](../../labs/P109/runtime.py)
