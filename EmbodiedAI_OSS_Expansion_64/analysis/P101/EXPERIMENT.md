# P101 实验与验收

## 复现入口

在增量目录运行 `bash labs/P101/verify.sh all`。也可独立执行 `env`、`offline`、`official`、`contract` 或 `upstream-test`。 [运行入口](../../labs/P101/verify.sh) · [环境配置](ENV.md)

## 场景与指标

| 阶段 | 场景 | 结果 | 证据 |
| --- | --- | --- | --- |
| L0 离线 | 静止释放、碰撞前速度高度、接触时间、负时间和非有限输入 | 4 个测试通过，所有越界输入产生 `ValueError`。 | [测试输出](../../runs/W50/P101/20261230T070813Z-offline.HnPc9I/stderr.log) |
| 官方案例 | 固定 6.3 Git 提交的 `hello_world.py`，源文件 Git blob 为 `20fb87b77f01ea286d93af8fefb1490d0456a7c3`，执行环境为 Isaac Sim 4.5 | Kit 无头启动，枚举一个活动 RTX 5080，完成 100 次更新、输出 `Hello World!` 并正常关停。 | [官方案例日志](../../runs/W50/P101/20261230T070813Z-official.I9vt9x/stdout.log) · [源码 blob](../../runs/W50/P101/20261230T070813Z-official.I9vt9x/example-blob.txt) |
| L1 合成立方体 | 1 kg、0.50 m 方块，质心初高 1.50 m。CPU PhysX 步长 1/120 s，共 240 步。记录实际接触力。 | 第一次触地约 0.5083 s，解析参考约 0.5048 s。0.10 s 实测质心 1.44686 m。最终质心 0.2499999 m，最后 30 步平均支撑力约 9.8100 N。 | [指标](../../runs/W50/P101/20261230T070816Z-contract.kpyx1X/metrics.json) · [轨迹](../../runs/W50/P101/20261230T070816Z-contract.kpyx1X/trace.json) · [USD](../../runs/W50/P101/20261230T070816Z-contract.kpyx1X/synthetic_drop.usda) |
| 上游原生用例 | Isaac Sim 4.5 安装包中的 `test_simulation_context.py`，用原始 Kit 测试运行器执行 | `test_singleton` 和 `test_set_defaults` 两项通过，发行包原文件的 SHA-256 写入指标。 | [原生测试指标](../../runs/W50/P101/20261230T070821Z-upstream-test.X9Gkvs/metrics.json) |

正式脚本在记录轨迹前将垂直初速度设为零。早期诊断发现 Isaac Sim 的 `World.reset()` 内部先推进两步，导致首次采样已经有约 −0.1635 m/s 的速度。修正释放边界后，碰撞前高度、触地时刻和静止接触力均符合验收条件。 [早期诊断轨迹](../../runs/W50/P101/20261230T070613Z-contract.JF4YA2/trace.json)

Kit 启动日志覆盖 Vulkan 设备识别。当前实测范围为空场景更新、合成立方体动力学及与本地发行包相符的仿真上下文测试。相机、深度传感器、IMU、ROS 2 Bridge 和 Isaac Sim 6.3 同版本执行仍待验证。 [阶段证据](status.md)
