# P001 PX4 四旋翼 SIH源码

提交 `24e09cf8a2cb710d6de7c30a10911fcdc08ff775`。

1. 官方 SIH 快速入口选择 quadx，复制路径中的 CMake 配置只关闭 Gazebo 包查找。 [docs/en/sim_sih/index.md:45](https://github.com/PX4/PX4-Autopilot/blob/24e09cf8a2cb710d6de7c30a10911fcdc08ff775/docs/en/sim_sih/index.md#L45)
2. Sih 更新模拟模型和传感器，通过 uORB 与飞控交换数据。 [src/modules/simulation/simulator_sih/sih.cpp:108](https://github.com/PX4/PX4-Autopilot/blob/24e09cf8a2cb710d6de7c30a10911fcdc08ff775/src/modules/simulation/simulator_sih/sih.cpp#L108)
3. 锁步循环以微秒推进，收到执行器更新后等待各参与模块，避免用旧帧。 [src/modules/simulation/simulator_sih/sih.cpp:164](https://github.com/PX4/PX4-Autopilot/blob/24e09cf8a2cb710d6de7c30a10911fcdc08ff775/src/modules/simulation/simulator_sih/sih.cpp#L164)
4. 官方 tests 子命令提供 mathlib，用例覆盖矩阵与四元数操作。 [src/systemcmds/tests/tests_main.c:93](https://github.com/PX4/PX4-Autopilot/blob/24e09cf8a2cb710d6de7c30a10911fcdc08ff775/src/systemcmds/tests/tests_main.c#L93)
