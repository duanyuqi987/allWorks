# P130 官方场景与 DDS 回环

在增量目录运行 `bash labs/P130/verify.sh all`。分阶段命令如下。

```bash
bash labs/P130/verify.sh models
bash labs/P130/verify.sh env
bash labs/P130/verify.sh offline
bash labs/P130/verify.sh official
bash labs/P130/verify.sh bridge
bash labs/P130/verify.sh contract
bash labs/P130/verify.sh sdk2py
bash labs/P130/verify.sh upstream-test
```

| 阶段 | 实跑范围 | 结果 |
| --- | --- | --- |
| 模型准备 | 从固定提交物化两个官方模型目录，并逐文件核对 Git blob | 94 项匹配。 |
| L0 布局测试 | 小型 MJCF 的正常位置、速度与力矩布局，以及缺失力矩、顺序错误、关联关节错误 | 4 项通过。 |
| CPU 官方案例 | GO2 与 G1 默认 `scene.xml`，各 100 步，使用上游 Python 配置的 5 ms 步长 | 两模型实际推进 0.5 s，两次重复的 `qpos/qvel` 完全一致。GO2 校验 12 路执行器和 41 个传感器，G1 校验 29 路执行器和 95 个传感器。 |
| DDS 自动化 | 独立回环 domain 183，原版 `Go2Bridge` 和 `G1Bridge`，对应 `unitree_go` 和 `unitree_hg` | 两种 IDL 都正确映射 0.125 N·m 虚拟命令。计算后的第一个执行器力为 0.125，回读位置、速度与力矩最大绝对误差分别按 GO2 和 G1 汇总，小于 `1.3e-7`。 |
| 上游原版 DDS 测试 | 原版 Python `test_unitree_sdk2.py` 与原版 C++ GO2 桥接分别运行在同一独立回环的两个进程，使用 domain 1 | 12 路 1.0 N·m 虚拟命令全部写入 MuJoCo，原文件实际打印机身位置和 IMU。验收退出 0，样例无限循环由执行器发出 SIGTERM 结束，样例原始退出码为 143。 |

CPU 用例从上游默认姿态运行。GO2 机身由 0.445 m 降至约 0.07684 m，G1 由 0.793 m 变化至约 0.78800 m。每个物理步用 `mj_contactForce` 读取与地面有关的接触。两模型最大单接触法向力分别为约 1366.04 N 和 130.40 N。GO2 结果记录无控制状态下的下落与接触，桥接测试核查虚拟命令与状态回传。 [实测物理指标](../../runs/W59/P130/20261230T072247Z-official.iDm8Fk/metrics.json) · [GO2 DDS](../../runs/W59/P130/20261230T072303Z-contract.22n4eE/go2-dds.json) · [G1 DDS](../../runs/W59/P130/20261230T072303Z-contract.22n4eE/g1-dds.json) · [上游 DDS 测试](../../runs/W59/P130/20261230T072306Z-upstream-test.Lf2Hpa/stdout.log)

资源核查中，G1 默认场景含有 `../height_field.png` 与 `../unitree_hfield.png` 引用。最初先用无这两项引用的官方 `scene_29dof.xml` 验证主模型。物化全部原版文件后，MuJoCo 4.2 成功加载默认 `scene.xml`，正式证据采用默认入口。 [首次 29 自由度场景运行](../../runs/W59/P130/20261230T071707Z-official.h91myb/metrics.json)

本轮使用无头 CPU 仿真和只含 `lo` 的独立网络命名空间。图形窗口、输入手柄与实体设备接口留待各自的专项验收。 [网络与运行配置](ENV.md) · [完整阶段证据](status.md)
