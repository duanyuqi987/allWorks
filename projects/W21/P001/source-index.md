# P001 上游源码索引

课程周次 W21。真实提交为 24e09cf8a2cb710d6de7c30a10911fcdc08ff775，Git 树有 15888 条文件或子模块记录。

[固定提交](https://github.com/PX4/PX4-Autopilot/tree/24e09cf8a2cb710d6de7c30a10911fcdc08ff775) · [课程阅读要求](../../../inputs/EmbodiedAI_95_Labs_48Weeks/weeks/W21/P001_px4-autopilot/SOURCE_MAP.md)

以下入口来自该提交的文件树。调用链、可运行用例与测试结果见各项目验收记录。

## 课程提及路径

- [msg/ActionRequest.msg](https://github.com/PX4/PX4-Autopilot/blob/24e09cf8a2cb710d6de7c30a10911fcdc08ff775/msg/ActionRequest.msg)
- [msg/ActuatorArmed.msg](https://github.com/PX4/PX4-Autopilot/blob/24e09cf8a2cb710d6de7c30a10911fcdc08ff775/msg/ActuatorArmed.msg)
- [msg/ActuatorControlsStatus.msg](https://github.com/PX4/PX4-Autopilot/blob/24e09cf8a2cb710d6de7c30a10911fcdc08ff775/msg/ActuatorControlsStatus.msg)
- [msg/ActuatorOutputs.msg](https://github.com/PX4/PX4-Autopilot/blob/24e09cf8a2cb710d6de7c30a10911fcdc08ff775/msg/ActuatorOutputs.msg)
- [msg/ActuatorServosTrim.msg](https://github.com/PX4/PX4-Autopilot/blob/24e09cf8a2cb710d6de7c30a10911fcdc08ff775/msg/ActuatorServosTrim.msg)
- [msg/ActuatorTest.msg](https://github.com/PX4/PX4-Autopilot/blob/24e09cf8a2cb710d6de7c30a10911fcdc08ff775/msg/ActuatorTest.msg)
- [msg/AdcReport.msg](https://github.com/PX4/PX4-Autopilot/blob/24e09cf8a2cb710d6de7c30a10911fcdc08ff775/msg/AdcReport.msg)
- [msg/Airspeed.msg](https://github.com/PX4/PX4-Autopilot/blob/24e09cf8a2cb710d6de7c30a10911fcdc08ff775/msg/Airspeed.msg)
- [msg/AirspeedValidatorStatus.msg](https://github.com/PX4/PX4-Autopilot/blob/24e09cf8a2cb710d6de7c30a10911fcdc08ff775/msg/AirspeedValidatorStatus.msg)
- [msg/AutotuneAttitudeControlStatus.msg](https://github.com/PX4/PX4-Autopilot/blob/24e09cf8a2cb710d6de7c30a10911fcdc08ff775/msg/AutotuneAttitudeControlStatus.msg)
- [msg/BatteryInfo.msg](https://github.com/PX4/PX4-Autopilot/blob/24e09cf8a2cb710d6de7c30a10911fcdc08ff775/msg/BatteryInfo.msg)
- [msg/ButtonEvent.msg](https://github.com/PX4/PX4-Autopilot/blob/24e09cf8a2cb710d6de7c30a10911fcdc08ff775/msg/ButtonEvent.msg)

本类识别 772 条。

## 依赖与许可证

- [CMakeLists.txt](https://github.com/PX4/PX4-Autopilot/blob/24e09cf8a2cb710d6de7c30a10911fcdc08ff775/CMakeLists.txt)
- [LICENSE](https://github.com/PX4/PX4-Autopilot/blob/24e09cf8a2cb710d6de7c30a10911fcdc08ff775/LICENSE)
- [Makefile](https://github.com/PX4/PX4-Autopilot/blob/24e09cf8a2cb710d6de7c30a10911fcdc08ff775/Makefile)
- [package.xml](https://github.com/PX4/PX4-Autopilot/blob/24e09cf8a2cb710d6de7c30a10911fcdc08ff775/package.xml)
- [README.md](https://github.com/PX4/PX4-Autopilot/blob/24e09cf8a2cb710d6de7c30a10911fcdc08ff775/README.md)

本类识别 5 条。

## 官方示例线索

- [src/examples/dyn_hello/hello.cpp](https://github.com/PX4/PX4-Autopilot/blob/24e09cf8a2cb710d6de7c30a10911fcdc08ff775/src/examples/dyn_hello/hello.cpp)
- [src/examples/fake_gps/FakeGps.cpp](https://github.com/PX4/PX4-Autopilot/blob/24e09cf8a2cb710d6de7c30a10911fcdc08ff775/src/examples/fake_gps/FakeGps.cpp)
- [src/examples/fake_gps/FakeGps.hpp](https://github.com/PX4/PX4-Autopilot/blob/24e09cf8a2cb710d6de7c30a10911fcdc08ff775/src/examples/fake_gps/FakeGps.hpp)
- [src/examples/fake_imu/FakeImu.cpp](https://github.com/PX4/PX4-Autopilot/blob/24e09cf8a2cb710d6de7c30a10911fcdc08ff775/src/examples/fake_imu/FakeImu.cpp)
- [src/examples/fake_imu/FakeImu.hpp](https://github.com/PX4/PX4-Autopilot/blob/24e09cf8a2cb710d6de7c30a10911fcdc08ff775/src/examples/fake_imu/FakeImu.hpp)
- [src/examples/fake_magnetometer/FakeMagnetometer.cpp](https://github.com/PX4/PX4-Autopilot/blob/24e09cf8a2cb710d6de7c30a10911fcdc08ff775/src/examples/fake_magnetometer/FakeMagnetometer.cpp)
- [src/examples/fake_magnetometer/FakeMagnetometer.hpp](https://github.com/PX4/PX4-Autopilot/blob/24e09cf8a2cb710d6de7c30a10911fcdc08ff775/src/examples/fake_magnetometer/FakeMagnetometer.hpp)
- [src/examples/hello/hello_example.cpp](https://github.com/PX4/PX4-Autopilot/blob/24e09cf8a2cb710d6de7c30a10911fcdc08ff775/src/examples/hello/hello_example.cpp)
- [src/examples/hello/hello_example.h](https://github.com/PX4/PX4-Autopilot/blob/24e09cf8a2cb710d6de7c30a10911fcdc08ff775/src/examples/hello/hello_example.h)
- [src/examples/hello/hello_main.cpp](https://github.com/PX4/PX4-Autopilot/blob/24e09cf8a2cb710d6de7c30a10911fcdc08ff775/src/examples/hello/hello_main.cpp)
- [src/examples/hello/hello_start.cpp](https://github.com/PX4/PX4-Autopilot/blob/24e09cf8a2cb710d6de7c30a10911fcdc08ff775/src/examples/hello/hello_start.cpp)
- [src/examples/matlab_csv_serial/matlab_csv_serial.c](https://github.com/PX4/PX4-Autopilot/blob/24e09cf8a2cb710d6de7c30a10911fcdc08ff775/src/examples/matlab_csv_serial/matlab_csv_serial.c)

本类识别 16 条。

## 测试与持续集成线索

- [test/ros_test_runner.py](https://github.com/PX4/PX4-Autopilot/blob/24e09cf8a2cb710d6de7c30a10911fcdc08ff775/test/ros_test_runner.py)
- [test/test_mavlink_param_validation.py](https://github.com/PX4/PX4-Autopilot/blob/24e09cf8a2cb710d6de7c30a10911fcdc08ff775/test/test_mavlink_param_validation.py)
- [test/test_ros_test_runner.py](https://github.com/PX4/PX4-Autopilot/blob/24e09cf8a2cb710d6de7c30a10911fcdc08ff775/test/test_ros_test_runner.py)
- [.github/workflows/build_all_targets.yml](https://github.com/PX4/PX4-Autopilot/blob/24e09cf8a2cb710d6de7c30a10911fcdc08ff775/.github/workflows/build_all_targets.yml)
- [.github/workflows/build_deb_package.yml](https://github.com/PX4/PX4-Autopilot/blob/24e09cf8a2cb710d6de7c30a10911fcdc08ff775/.github/workflows/build_deb_package.yml)
- [.github/workflows/checks.yml](https://github.com/PX4/PX4-Autopilot/blob/24e09cf8a2cb710d6de7c30a10911fcdc08ff775/.github/workflows/checks.yml)
- [.github/workflows/clang-tidy.yml](https://github.com/PX4/PX4-Autopilot/blob/24e09cf8a2cb710d6de7c30a10911fcdc08ff775/.github/workflows/clang-tidy.yml)
- [.github/workflows/commit_checks.yml](https://github.com/PX4/PX4-Autopilot/blob/24e09cf8a2cb710d6de7c30a10911fcdc08ff775/.github/workflows/commit_checks.yml)
- [.github/workflows/commit_checks_comments.yml](https://github.com/PX4/PX4-Autopilot/blob/24e09cf8a2cb710d6de7c30a10911fcdc08ff775/.github/workflows/commit_checks_comments.yml)
- [.github/workflows/compile_macos.yml](https://github.com/PX4/PX4-Autopilot/blob/24e09cf8a2cb710d6de7c30a10911fcdc08ff775/.github/workflows/compile_macos.yml)
- [.github/workflows/compile_ubuntu.yml](https://github.com/PX4/PX4-Autopilot/blob/24e09cf8a2cb710d6de7c30a10911fcdc08ff775/.github/workflows/compile_ubuntu.yml)
- [.github/workflows/create_px4_msgs_release_branch.yml](https://github.com/PX4/PX4-Autopilot/blob/24e09cf8a2cb710d6de7c30a10911fcdc08ff775/.github/workflows/create_px4_msgs_release_branch.yml)

本类识别 398 条。
