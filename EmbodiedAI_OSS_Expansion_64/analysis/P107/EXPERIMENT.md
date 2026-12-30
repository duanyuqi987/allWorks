# P107 ManiSkill 实测与复跑

本轮使用 Panda 和固定源码的 `PickCube-v1`，任务始终运行在软件仿真进程。测试于 2026-12-30 执行。

| 场景与配置 | 结果 | 证据 |
| --- | --- | --- |
| 原版随机动作 CLI，CPU、状态观测、种子 `17` | 完成 50 步，`truncated=True`，本次随机轨迹 `success=False`，进程退出 `0`。 | [原版命令](../../runs/W51/P107/20261230T072314Z-official.tNHlIL/argv.sh) · [50 步日志](../../runs/W51/P107/20261230T072314Z-official.tNHlIL/stdout.log) |
| 课程状态观测，8 步 | 验证同种子重置、8 维合法动作、有限奖励和原生状态恢复。累计回报 `0.339512`，状态向量变化范数 `1.092263`。 | [指标](../../runs/W51/P107/20261230T072627Z-offline.uqhO26/metrics.json) |
| 同种子离屏 RGB-D，8 步 | 初末 RGB 为 128×128×3，内外参符合形状约定，两帧各 16,384 个正深度像素，深度中位数 664 mm。 | [初帧](../../runs/W51/P107/20261230T072520Z-contract.BQscDR/initial.png) · [末帧](../../runs/W51/P107/20261230T072520Z-contract.BQscDR/final.png) · [指标](../../runs/W51/P107/20261230T072520Z-contract.BQscDR/metrics.json) |
| CPU 单进程两环境负例 | `num_envs=2` 触发本版官方拒绝路径，保留原生错误信息。 | [负例日志](../../runs/W51/P107/20261230T072520Z-contract.ZaMAGO/stdout.log) |
| 固定源码上游测试 | 19 项通过。覆盖 PickCube 初始化和步进、状态与视觉观测组合、Pose 数学及观测模式。对应测试使用相同软件 Vulkan 设备参数。 | [测试输出](../../runs/W51/P107/20261230T072520Z-upstream-test.dBNPL8/stdout.log) |

### 官方规划轨迹

在私有 NumPy `1.26.4` 覆盖层调用原版 Panda 规划解，种子 `0` 的记录包含 74 个八维动作，盒子最高抬升 `0.266202 m`，结束时离目标 `0.007166 m`。上游 `success=True`，同时终止与截断标志为真。默认 50 步已截断，规划演示继续执行至 74 步并满足摆放条件。成功结果适用于该演示的执行长度。 [轨迹指标](../../runs/W51/P107/20261230T073052Z-official.w9TlCn/metrics.json) · [HDF5 轨迹](../../runs/W51/P107/20261230T073052Z-official.w9TlCn/trajectory/pick-cube.h5) · [轨迹元数据](../../runs/W51/P107/20261230T073052Z-official.w9TlCn/trajectory/pick-cube.json)

### 固定环境复跑

从增量根目录按 [环境页](ENV.md) 准备后运行。

```bash
bash scripts/run-check.sh P107 official 160 -- unshare --user --map-root-user --net --kill-child bash -euc '
    source "$EW_LAB/runtime.sh"
    "$p107_python" -m mani_skill.examples.demo_random_action --env-id PickCube-v1 --obs-mode state \
        --sim-backend cpu --render-backend none --render-mode none --seed 17
'
bash scripts/run-check.sh P107 offline 120 -- unshare --user --map-root-user --net --kill-child bash -euc '
    source "$EW_LAB/runtime.sh"
    "$p107_python" "$EW_LAB/check-pick-cube.py"
'
bash scripts/run-check.sh P107 contract 160 -- unshare --user --map-root-user --net --kill-child bash -euc '
    source "$EW_LAB/runtime.sh"
    "$p107_python" "$EW_LAB/check-pick-cube.py" --rgbd
'
bash scripts/run-check.sh P107 upstream-test 180 -- unshare --user --map-root-user --net --kill-child bash -euc '
    source "$EW_LAB/runtime.sh"
    export PYTEST_DISABLE_PLUGIN_AUTOLOAD=1
    "$p107_python" "$EW_LAB/run-upstream.py"
'
```

完成 [规划覆盖层安装](ENV.md) 后，可复跑抓取轨迹。

```bash
bash scripts/run-check.sh P107 official 180 -- unshare --user --map-root-user --net --kill-child bash -euc '
    source "$EW_LAB/runtime.sh"
    export PYTHONPATH="$EW_ROOT/envs/P107/planner-numpy1:$PYTHONPATH"
    ulimit -c 0
    "$p107_python" -X faulthandler "$EW_LAB/check-planner.py"
'
```

材质、视角与深度值来自仿真相机。GPU 多环境吞吐、CPU 多进程向量化和学习策略训练留待各自实测。
