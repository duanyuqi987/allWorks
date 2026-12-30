# P002 上游源码索引

课程周次 W22。真实提交为 c48f309951ac40de8e596585094d78eda64bd524，Git 树有 8781 条文件或子模块记录。

[固定提交](https://github.com/ArduPilot/ardupilot/tree/c48f309951ac40de8e596585094d78eda64bd524) · [课程阅读要求](../../../inputs/EmbodiedAI_95_Labs_48Weeks/weeks/W22/P002_ardupilot/SOURCE_MAP.md)

以下入口来自该提交的文件树。调用链、可运行用例与测试结果见各项目验收记录。

## 课程提及路径

- [ArduCopter/mode_auto.cpp](https://github.com/ArduPilot/ardupilot/blob/c48f309951ac40de8e596585094d78eda64bd524/ArduCopter/mode_auto.cpp)
- [libraries/AP_NavEKF3/AP_NavEKF3.cpp](https://github.com/ArduPilot/ardupilot/blob/c48f309951ac40de8e596585094d78eda64bd524/libraries/AP_NavEKF3/AP_NavEKF3.cpp)
- [libraries/AP_NavEKF3/AP_NavEKF3.h](https://github.com/ArduPilot/ardupilot/blob/c48f309951ac40de8e596585094d78eda64bd524/libraries/AP_NavEKF3/AP_NavEKF3.h)
- [libraries/AP_NavEKF3/AP_NavEKF3_AirDataFusion.cpp](https://github.com/ArduPilot/ardupilot/blob/c48f309951ac40de8e596585094d78eda64bd524/libraries/AP_NavEKF3/AP_NavEKF3_AirDataFusion.cpp)
- [libraries/AP_NavEKF3/AP_NavEKF3_Control.cpp](https://github.com/ArduPilot/ardupilot/blob/c48f309951ac40de8e596585094d78eda64bd524/libraries/AP_NavEKF3/AP_NavEKF3_Control.cpp)
- [libraries/AP_NavEKF3/AP_NavEKF3_core.cpp](https://github.com/ArduPilot/ardupilot/blob/c48f309951ac40de8e596585094d78eda64bd524/libraries/AP_NavEKF3/AP_NavEKF3_core.cpp)
- [libraries/AP_NavEKF3/AP_NavEKF3_core.h](https://github.com/ArduPilot/ardupilot/blob/c48f309951ac40de8e596585094d78eda64bd524/libraries/AP_NavEKF3/AP_NavEKF3_core.h)
- [libraries/AP_NavEKF3/AP_NavEKF3_feature.h](https://github.com/ArduPilot/ardupilot/blob/c48f309951ac40de8e596585094d78eda64bd524/libraries/AP_NavEKF3/AP_NavEKF3_feature.h)
- [libraries/AP_NavEKF3/AP_NavEKF3_GyroBias.cpp](https://github.com/ArduPilot/ardupilot/blob/c48f309951ac40de8e596585094d78eda64bd524/libraries/AP_NavEKF3/AP_NavEKF3_GyroBias.cpp)
- [libraries/AP_NavEKF3/AP_NavEKF3_Logging.cpp](https://github.com/ArduPilot/ardupilot/blob/c48f309951ac40de8e596585094d78eda64bd524/libraries/AP_NavEKF3/AP_NavEKF3_Logging.cpp)
- [libraries/AP_NavEKF3/AP_NavEKF3_MagFusion.cpp](https://github.com/ArduPilot/ardupilot/blob/c48f309951ac40de8e596585094d78eda64bd524/libraries/AP_NavEKF3/AP_NavEKF3_MagFusion.cpp)
- [libraries/AP_NavEKF3/AP_NavEKF3_Measurements.cpp](https://github.com/ArduPilot/ardupilot/blob/c48f309951ac40de8e596585094d78eda64bd524/libraries/AP_NavEKF3/AP_NavEKF3_Measurements.cpp)

本类识别 24 条。

## 依赖与许可证

- [COPYING.txt](https://github.com/ArduPilot/ardupilot/blob/c48f309951ac40de8e596585094d78eda64bd524/COPYING.txt)
- [Dockerfile](https://github.com/ArduPilot/ardupilot/blob/c48f309951ac40de8e596585094d78eda64bd524/Dockerfile)
- [pyproject.toml](https://github.com/ArduPilot/ardupilot/blob/c48f309951ac40de8e596585094d78eda64bd524/pyproject.toml)
- [README.md](https://github.com/ArduPilot/ardupilot/blob/c48f309951ac40de8e596585094d78eda64bd524/README.md)

本类识别 4 条。

## 官方示例线索

- [Tools/autotest/examples.py](https://github.com/ArduPilot/ardupilot/blob/c48f309951ac40de8e596585094d78eda64bd524/Tools/autotest/examples.py)
- [libraries/AP_Camera/examples/gst_rtsp_server.py](https://github.com/ArduPilot/ardupilot/blob/c48f309951ac40de8e596585094d78eda64bd524/libraries/AP_Camera/examples/gst_rtsp_server.py)
- [libraries/AP_Camera/examples/gst_rtsp_to_wx.py](https://github.com/ArduPilot/ardupilot/blob/c48f309951ac40de8e596585094d78eda64bd524/libraries/AP_Camera/examples/gst_rtsp_to_wx.py)
- [libraries/AP_Camera/examples/gst_udp_to_rtsp.py](https://github.com/ArduPilot/ardupilot/blob/c48f309951ac40de8e596585094d78eda64bd524/libraries/AP_Camera/examples/gst_udp_to_rtsp.py)
- [libraries/AP_Camera/examples/gst_udp_to_wx.py](https://github.com/ArduPilot/ardupilot/blob/c48f309951ac40de8e596585094d78eda64bd524/libraries/AP_Camera/examples/gst_udp_to_wx.py)
- [libraries/AP_InertialSensor/examples/coning.py](https://github.com/ArduPilot/ardupilot/blob/c48f309951ac40de8e596585094d78eda64bd524/libraries/AP_InertialSensor/examples/coning.py)
- [libraries/SITL/examples/follow-copter.sh](https://github.com/ArduPilot/ardupilot/blob/c48f309951ac40de8e596585094d78eda64bd524/libraries/SITL/examples/follow-copter.sh)
- [libraries/SITL/examples/follow-mavproxy.sh](https://github.com/ArduPilot/ardupilot/blob/c48f309951ac40de8e596585094d78eda64bd524/libraries/SITL/examples/follow-mavproxy.sh)
- [Tools/Replay/examples/rewrite-RFND-values-to-floats.py](https://github.com/ArduPilot/ardupilot/blob/c48f309951ac40de8e596585094d78eda64bd524/Tools/Replay/examples/rewrite-RFND-values-to-floats.py)
- [libraries/AC_PID/examples/AC_PID_test/AC_PID_test.cpp](https://github.com/ArduPilot/ardupilot/blob/c48f309951ac40de8e596585094d78eda64bd524/libraries/AC_PID/examples/AC_PID_test/AC_PID_test.cpp)
- [libraries/AP_AHRS/examples/AHRS_Test/AHRS_Test.cpp](https://github.com/ArduPilot/ardupilot/blob/c48f309951ac40de8e596585094d78eda64bd524/libraries/AP_AHRS/examples/AHRS_Test/AHRS_Test.cpp)
- [libraries/AP_Airspeed/examples/Airspeed/Airspeed.cpp](https://github.com/ArduPilot/ardupilot/blob/c48f309951ac40de8e596585094d78eda64bd524/libraries/AP_Airspeed/examples/Airspeed/Airspeed.cpp)

本类识别 161 条。

## 测试与持续集成线索

- [tests/AP_gtest.h](https://github.com/ArduPilot/ardupilot/blob/c48f309951ac40de8e596585094d78eda64bd524/tests/AP_gtest.h)
- [tests/test_bootloader_network_headers.py](https://github.com/ArduPilot/ardupilot/blob/c48f309951ac40de8e596585094d78eda64bd524/tests/test_bootloader_network_headers.py)
- [tests/test_pre_commit_copyright.py](https://github.com/ArduPilot/ardupilot/blob/c48f309951ac40de8e596585094d78eda64bd524/tests/test_pre_commit_copyright.py)
- [tests/test_pretty_diff_size.py](https://github.com/ArduPilot/ardupilot/blob/c48f309951ac40de8e596585094d78eda64bd524/tests/test_pretty_diff_size.py)
- [tests/test_process_scan_build_output.py](https://github.com/ArduPilot/ardupilot/blob/c48f309951ac40de8e596585094d78eda64bd524/tests/test_process_scan_build_output.py)
- [tests/test_run_in_terminal_window.py](https://github.com/ArduPilot/ardupilot/blob/c48f309951ac40de8e596585094d78eda64bd524/tests/test_run_in_terminal_window.py)
- [tests/test_vehicleinfo_defaults.py](https://github.com/ArduPilot/ardupilot/blob/c48f309951ac40de8e596585094d78eda64bd524/tests/test_vehicleinfo_defaults.py)
- [.github/workflows/cache_cleanup.yml](https://github.com/ArduPilot/ardupilot/blob/c48f309951ac40de8e596585094d78eda64bd524/.github/workflows/cache_cleanup.yml)
- [.github/workflows/colcon.yml](https://github.com/ArduPilot/ardupilot/blob/c48f309951ac40de8e596585094d78eda64bd524/.github/workflows/colcon.yml)
- [.github/workflows/cygwin_build.yml](https://github.com/ArduPilot/ardupilot/blob/c48f309951ac40de8e596585094d78eda64bd524/.github/workflows/cygwin_build.yml)
- [.github/workflows/esp32_build.yml](https://github.com/ArduPilot/ardupilot/blob/c48f309951ac40de8e596585094d78eda64bd524/.github/workflows/esp32_build.yml)
- [.github/workflows/labels-trigger.yml](https://github.com/ArduPilot/ardupilot/blob/c48f309951ac40de8e596585094d78eda64bd524/.github/workflows/labels-trigger.yml)

本类识别 207 条。
