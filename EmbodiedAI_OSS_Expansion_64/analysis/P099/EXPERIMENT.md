# P099 合成落体与官方 CPU 案例

| 阶段 | 结果 | 证据 |
| --- | --- | --- |
| L0 离线 | 6 个标准库用例通过，覆盖自由落体、首次触地、静止接触、恢复系数和非法参数。球心从 0.50 m 落到接触边界，步长 5 ms，首次触地 0.305 s，解析值为 0.302891 s，偏差 2.109 ms。 | [用例](../../runs/W49/P099/20261230T065731Z-offline.cn1Z6C/stderr.log) [指标](../../runs/W49/P099/20261230T065731Z-offline.JSLdqe/stdout.log) |
| 官方 CPU 双箱接触 | 固定提交的原版 `contact_manifold.py` 在无窗口模式退出 0。扰动重检与接触面裁剪各运行 8 步，观察到的接触点数量分别为 2–5 和 1–8。 | [上游实跑](../../runs/W49/P099/20261230T071051Z-official.ejIoMA/stdout.log) [运行参数](../../runs/W49/P099/20261230T071051Z-official.ejIoMA/argv.sh) |
| L1 课程 CPU 落体 | 使用 Genesis 原生球体与平面、5 ms 步长和 160 步。首次真实接触在 0.310 s，有 1 个接触点，此时球心高度 0.039662 m。最终球心高度为 0.049892 m，接近半径 0.05 m。 | [结果](../../runs/W49/P099/20261230T071217Z-contract.j8xMpa/result.json) [逐步轨迹](../../runs/W49/P099/20261230T071217Z-contract.j8xMpa/trajectory.json) |
| 上游 CPU 后端 | 原版 `test_basic_sim_subprocess` 在 CPU 通过两个用例，对应 Field 和 NDArray 模式，各创建箱体与地面并推进 10 步，3 个无关用例未选入。 | [通过记录](../../runs/W49/P099/20261230T071324Z-upstream-test.gIz7fp/stdout.log) [源码对象](../../runs/W49/P099/20261230T071324Z-upstream-test.gIz7fp/test-source.txt) |
| CPU 入门脚本 | 既有环境首轮在 `import genesis` 退出。实际官方选例使用几何基元双箱，Franka 资产对应的入门场景待运行。 | [首轮证据](../../runs/W49/P099/20261230T065731Z-official.7YEWsV/stderr.log) |

L0 使用半隐式欧拉法和接触几何投影解释步长误差。L1 则从 Genesis 刚体碰撞器读取接触记录。Quadrants 输出部分结构循环未保证串行执行顺序的警告，EGL 报告 DRI2 屏幕创建警告。两个场景均在 CPU 下完成，输出仅覆盖数值观测。 [运行诊断](../../runs/W49/P099/20261230T071217Z-contract.j8xMpa/stderr.log)

原测试框架依赖 pytest 的 forked 和 xdist 插件。首次在候选环境中缺少该插件参数，补齐公开发行插件后通过。 [插件缺失证据](../../runs/W49/P099/20261230T071133Z-upstream-test.t92qWq/stderr.log) [离线安装](../../runs/W49/P099/20261230T071323Z-build.Vi0WC3/stdout.log)

[复跑命令](../../labs/P099/README.md)
