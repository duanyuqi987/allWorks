# P002 ArduPilot 源码调用链

锁定开发版提交 `c48f309951ac40de8e596585094d78eda64bd524`。ArduCopter 的主机仿真仍运行真实飞控代码。此处选择内置四旋翼模型和仿真串口。

1. SITL 的 `_fdm_input_local` 读取模拟执行器输入，执行模型更新，更新模拟状态并推进调度时钟。时钟以微秒传给 HAL。 [SITL 连接点](https://github.com/ArduPilot/ardupilot/blob/c48f309951ac40de8e596585094d78eda64bd524/libraries/AP_HAL_SITL/SITL_State.cpp#L242)
2. `MultiCopter::update` 将执行器值交给机架模型计算力与转动，并更新刚体状态、位置及模拟传感器。 [四旋翼模型](https://github.com/ArduPilot/ardupilot/blob/c48f309951ac40de8e596585094d78eda64bd524/libraries/SITL/SIM_Multicopter.cpp#L63)
3. 模拟串口支持 `udpclient:127.0.0.1:14550`。课程在回环中订阅 MAVLink 姿态和 GPS 固定解。读取姿态的时间单位为毫秒。 [仿真串口入口](https://github.com/ArduPilot/ardupilot/blob/c48f309951ac40de8e596585094d78eda64bd524/libraries/AP_HAL_SITL/UARTDriver.cpp#L94)
4. `SIM_GPS` 的每实例 `ENABLE` 控制模拟源。上游 AP_Math 测试覆盖旋转、角度环绕和数值边界。 [GPS 模型参数](https://github.com/ArduPilot/ardupilot/blob/c48f309951ac40de8e596585094d78eda64bd524/libraries/SITL/SIM_GPS.cpp#L42) · [角度环绕测试](https://github.com/ArduPilot/ardupilot/blob/c48f309951ac40de8e596585094d78eda64bd524/libraries/AP_Math/tests/test_math.cpp#L400)
