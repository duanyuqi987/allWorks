# P109 固定厨房场景和抽屉短步进

| 阶段 | 测试配置及结果 | 证据 |
| --- | --- | --- |
| L0 离线 | 5 个标准库用例通过，覆盖匹配场景、无效布局、空指令、种子与指令变更。 | [逐项结果](../../runs/W52/P109/20261230T064932Z-offline.RyJKnc/stderr.log) |
| L1 官方任务 | v0.2 的 `OpenDrawer`，PandaOmron，布局 0、风格 0、种子 109，任务指令为 `open the left drawer`。12 维零动作推进 6 步，时间 0.30 s，关节位置 54 维。末帧终止，归一化开度约 2.89 × 10⁻⁷，`task_success=false`。 | [数值结果](../../runs/W52/P109/20261230T065247Z-official.TO04tP/result.json) [仿真轨迹](../../runs/W52/P109/20261230T065247Z-official.TO04tP/trajectory.json) |
| L1 课程对照 | 在两个新建的同条件场景中重复短回合。场景标签和语言一致，首帧及逐步关节位置最大绝对差为 0，阈值 10⁻⁷。 | [对照结果](../../runs/W52/P109/20261230T065257Z-contract.xPXGNS/result.json) |
| 上游资产选例 | v0.2 原版 `test_asset_load_speed.py` 加载单个 White Sink MJCF。本次报告 0.0461 s，范围为该模型的单次加载。 | [上游加载记录](../../runs/W52/P109/20261230T065300Z-upstream-test.HknaRV/stdout.log) [上游脚本](https://github.com/robocasa/robocasa/blob/756598a5be52e052339bb2d957426e39015c2afb/tests/test_asset_load_speed.py) |
| 上游确定性选例 | v0.2 原版 `test_env_determinism.py` 收集阶段退出 1，原因是 Robosuite v1.5.0 已不导出脚本引用的 `load_controller_config`。原用例无通过证据。 | [收集失败](../../runs/W52/P109/20261230T065201Z-upstream-test.brrapW/stderr.log) |

两个首轮失败都有直接证据。旧厨房任务默认忽略回合时限，课程显式使用 `ignore_done=False` 校验第 6 步终止。场景种子覆盖布局和摆放，机械臂默认高斯初始化噪声使用 NumPy 全局随机数，首帧差异延续到逐步比较。课程通过 `initialization_noise=None` 关闭这项噪声并保留原判定阈值。 [回合时限首轮](../../runs/W52/P109/20261230T064933Z-official.XGr38J/stderr.log) [初态噪声首轮](../../runs/W52/P109/20261230T065156Z-contract.mcZt62/stderr.log) [上游噪声实现](https://github.com/ARISE-Initiative/robosuite/blob/1a8701b90c07c6595ace4af9935d7c5ebe1baed3/robosuite/robots/robot.py#L242-L253)

本次结果适用于 v0.2 的单个厨房和选定资产场景。RoboCasa365 的依赖与资产、任务示范、数据集和模型训练仍缺实跑证据。 [复跑命令](../../labs/P109/README.md)
