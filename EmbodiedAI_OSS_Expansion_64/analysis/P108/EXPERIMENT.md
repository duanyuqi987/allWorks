# P108 动作接口与状态回放

| 阶段 | 测试配置及结果 | 证据 |
| --- | --- | --- |
| L0 离线 | 6 个标准库用例通过，包括错误维数、非有限动作、越界和终止后继续提交。 | [逐项结果](../../runs/W52/P108/20261230T064932Z-offline.JuegAt/stderr.log) |
| L1 官方任务 | v1.5.0 的 `PickPlaceCan`，Panda，20 Hz，7 维动作。6 步后记录仿真时间 0.30 s、71 维扁平状态和 `done=true`。 `task_success=false`。 | [数值结果](../../runs/W52/P108/20261230T065147Z-official.d0CG5g/result.json) [轨迹及动作范围](../../runs/W52/P108/20261230T065147Z-official.d0CG5g/trajectory.json) |
| L1 课程回放 | 同一个环境从首帧恢复，重放种子 108 生成的 6 个动作。状态最大绝对差为 2.75 × 10⁻¹³，阈值 10⁻⁵。8 维动作在进入仿真前拒绝，仿真状态保持一致。 | [回放结果](../../runs/W52/P108/20261230T065151Z-contract.AXVFzS/result.json) |
| 上游回放测试 | 固定检出的 `test_action_playback.py` 以未修改的源码运行，Git blob `cf82ee48b1813eb91b582c1baf29d615325f1c7e` 与 v1.5.0 同路径一致。 `Lift` 的 100 步回放逐元素精确相等。 | [原版测试记录](../../runs/W52/P108/20261230T065247Z-upstream-test.NujyvT/stdout.log) [运行参数](../../runs/W52/P108/20261230T065247Z-upstream-test.NujyvT/argv.sh) |

课程序列记录 7 个状态，包括首帧和每次动作后的状态。动作种子只固定动作矩阵。单次仿真首帧由原任务生成，复播使用该首帧，允许独立启动间的场景放置不同。运行不涉及图像、控制策略、示范文件或训练检查点。 [发行版上游回放测试](https://github.com/ARISE-Initiative/robosuite/blob/1a8701b90c07c6595ace4af9935d7c5ebe1baed3/tests/test_environments/test_action_playback.py)
