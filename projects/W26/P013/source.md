# P013 AirSim 原生仿真源码分析

源码固定在 `1ca93f6f77e4e8a39b2b241c1fe2764da4d7dd41`。本次跟随上游 `SimpleFlightTest` 使用 AirLib、固定步长时钟和快速物理引擎。

1. 上游用例构造 `SteppableClock`、仿真车辆参数、飞控 API、环境和 `PhysicsWorld`，再在剩余主体中请求模拟起飞和位置移动。课程探针复用同一装配路径，将检查限制在有限时长内。 [上游用例](https://github.com/microsoft/AirSim/blob/1ca93f6f77e4e8a39b2b241c1fe2764da4d7dd41/AirLibUnitTests/SimpleFlightTest.hpp#L18) [课程探针](native-probe.cpp)
2. `World::update` 先推进时钟，再更新对象与物理引擎。`MultiRotorPhysicsBody::updateSensorsAndController` 使用新运动状态更新传感器，随后更新控制器并传递各转子指令。 [时钟和步进](https://github.com/microsoft/AirSim/blob/1ca93f6f77e4e8a39b2b241c1fe2764da4d7dd41/AirLib/include/physics/World.hpp#L43) [动力学与控制路径](https://github.com/microsoft/AirSim/blob/1ca93f6f77e4e8a39b2b241c1fe2764da4d7dd41/AirLib/include/vehicles/multirotor/MultiRotorPhysicsBody.hpp#L84)
3. `SimpleFlightApi::setSimulatedGroundTruth` 把运动和环境对象交给飞控中的估计器。独立探针必须先完成这个绑定再重置 API，否则复位取得地理坐标时没有有效环境。 [真实状态的仿真入口](https://github.com/microsoft/AirSim/blob/1ca93f6f77e4e8a39b2b241c1fe2764da4d7dd41/AirLib/include/vehicles/multirotor/firmwares/simple_flight/SimpleFlightApi.hpp#L113)
4. 上游 `CelestialTests` 使用英文月份，传入的 `to_time_t` 默认格式要求两位数字月份。当前完整测试实际中止在太阳方位断言，分开报告可通过的原版 Quaternion 与 Settings 用例。 [日期夹具](https://github.com/microsoft/AirSim/blob/1ca93f6f77e4e8a39b2b241c1fe2764da4d7dd41/AirLibUnitTests/CelestialTests.hpp#L17) [默认解析格式](https://github.com/microsoft/AirSim/blob/1ca93f6f77e4e8a39b2b241c1fe2764da4d7dd41/AirLib/include/common/common_utils/Utils.hpp#L487)

## 天体夹具复核

数值失败有两个独立成因。原夹具的月份是英文 `February`，默认 `%m` 解析会设置失败位，原函数仍把未完整填写的 `std::tm` 交给 `mktime`。显式提供 `%B` 后，`mktime` 仍使用进程时区。夹具地点经度约为西经 122.12°，其三个断言在 `America/Los_Angeles` 时区复现通过。 [夹具](https://github.com/microsoft/AirSim/blob/1ca93f6f77e4e8a39b2b241c1fe2764da4d7dd41/AirLibUnitTests/CelestialTests.hpp#L17) [时间转换](https://github.com/microsoft/AirSim/blob/1ca93f6f77e4e8a39b2b241c1fe2764da4d7dd41/AirLib/include/common/common_utils/Utils.hpp#L487)

原测试入口在天体夹具通过后继续运行 `SimpleFlightTest`。实测堆栈停在 `MultiRotorParamsFactory::createConfig` 对车辆设定的读取。上游这个用例在读取 `SimpleFlight` 设定前未调用 `AirSimSettings::load`，而较早通过的独立物理探针显式初始化了设定和仿真状态。 [原入口](https://github.com/microsoft/AirSim/blob/1ca93f6f77e4e8a39b2b241c1fe2764da4d7dd41/AirLibUnitTests/main.cpp#L13) [飞行用例](https://github.com/microsoft/AirSim/blob/1ca93f6f77e4e8a39b2b241c1fe2764da4d7dd41/AirLibUnitTests/SimpleFlightTest.hpp#L23) [堆栈](../../../runs/W26/P013/20261230T025116Z-upstream-test.WYWQYa/stdout.log)
