# P005 Crazyflie 固件主机轨迹仿真源码

提交 `b8654829626bff67e492cd948ae27aa0303d5660`。

1. 官方文档列出原生绑定编译与 Python 自动测命令。 [docs/building-and-flashing/build.md:128](https://github.com/bitcraze/crazyflie-firmware/blob/b8654829626bff67e492cd948ae27aa0303d5660/docs/building-and-flashing/build.md#L128)
2. 起降基元建立带时长的分段多项式，轨迹在给定米高度和秒时间定义状态。 [src/modules/src/planner.c:45](https://github.com/bitcraze/crazyflie-firmware/blob/b8654829626bff67e492cd948ae27aa0303d5660/src/modules/src/planner.c#L45)
3. plan_current_goal 计算当前时刻和边界状态。 [src/modules/src/planner.c:111](https://github.com/bitcraze/crazyflie-firmware/blob/b8654829626bff67e492cd948ae27aa0303d5660/src/modules/src/planner.c#L111)
4. plan_takeoff 判断已有轨迹状态，再创建新目标。上游 test_planner 检查终点位置与末速度。 [src/modules/src/planner.c:154](https://github.com/bitcraze/crazyflie-firmware/blob/b8654829626bff67e492cd948ae27aa0303d5660/src/modules/src/planner.c#L154)
