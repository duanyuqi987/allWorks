# P109 RoboCasa 厨房任务

W52 · A14。RoboCasa 在 Robosuite 和 MuJoCo 上构造程序化厨房场景，把布局、风格、物体、语言指令和成功条件组合成操作任务。课程选择 PandaOmron 的 `OpenDrawer`，观察语言标签、时间、关节坐标与抽屉开度。

源码固定为 RoboCasa365 1.0.1 的 `8471065f52d088a0070d310c0d6ed599d099089e`。本机运行与 v0.2 的上游提交 `756598a5be52e052339bb2d957426e39015c2afb` 对齐，并用本机已安装对应厨房资产。复现范围是一个固定场景、短步进和单个水槽资产载入。新版 365 的场景、数据、策略及训练检查点没有实跑证据。

建议从 `OpenDrawer → Kitchen → Robosuite.step` 跟踪一次任务。末帧抽屉开度约为 2.89 × 10⁻⁷，未达到任务成功阈值 0.95。

[验收状态](status.md) · [源码路径](SOURCE_MAP.md) · [运行环境](ENV.md) · [实测](EXPERIMENT.md) · [许可](LICENSE_REVIEW.md) · [复跑命令](../../labs/P109/README.md)
