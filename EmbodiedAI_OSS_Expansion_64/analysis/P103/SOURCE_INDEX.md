# P103 gazebosim/gz-sim 上游源码入口

固定提交 `1f03fd8b5c61b68361dd5a8ea42532873eae810a`，本次读取了 160 个实际检出文件。
Python 解析通过 0 个，失败 0 个。使用 Python 3.12.13。
本节是静态检查。执行官方案例、构建扩展和运行上游测试均以对应阶段的实测为准。

## 构建与环境清单

- [CMakeLists.txt](https://github.com/gazebosim/gz-sim/blob/1f03fd8b5c61b68361dd5a8ea42532873eae810a/CMakeLists.txt)
- [examples/CMakeLists.txt](https://github.com/gazebosim/gz-sim/blob/1f03fd8b5c61b68361dd5a8ea42532873eae810a/examples/CMakeLists.txt)
- [examples/plugin/command_actor/CMakeLists.txt](https://github.com/gazebosim/gz-sim/blob/1f03fd8b5c61b68361dd5a8ea42532873eae810a/examples/plugin/command_actor/CMakeLists.txt)
- [examples/plugin/custom_component/CMakeLists.txt](https://github.com/gazebosim/gz-sim/blob/1f03fd8b5c61b68361dd5a8ea42532873eae810a/examples/plugin/custom_component/CMakeLists.txt)
- [examples/plugin/custom_sensor_system/CMakeLists.txt](https://github.com/gazebosim/gz-sim/blob/1f03fd8b5c61b68361dd5a8ea42532873eae810a/examples/plugin/custom_sensor_system/CMakeLists.txt)
- [examples/plugin/gui_system_plugin/CMakeLists.txt](https://github.com/gazebosim/gz-sim/blob/1f03fd8b5c61b68361dd5a8ea42532873eae810a/examples/plugin/gui_system_plugin/CMakeLists.txt)
- [examples/plugin/hello_world/CMakeLists.txt](https://github.com/gazebosim/gz-sim/blob/1f03fd8b5c61b68361dd5a8ea42532873eae810a/examples/plugin/hello_world/CMakeLists.txt)
- [examples/plugin/priority_printer_plugin/CMakeLists.txt](https://github.com/gazebosim/gz-sim/blob/1f03fd8b5c61b68361dd5a8ea42532873eae810a/examples/plugin/priority_printer_plugin/CMakeLists.txt)
- [examples/plugin/rendering_plugins/CMakeLists.txt](https://github.com/gazebosim/gz-sim/blob/1f03fd8b5c61b68361dd5a8ea42532873eae810a/examples/plugin/rendering_plugins/CMakeLists.txt)
- [examples/plugin/reset_plugin/CMakeLists.txt](https://github.com/gazebosim/gz-sim/blob/1f03fd8b5c61b68361dd5a8ea42532873eae810a/examples/plugin/reset_plugin/CMakeLists.txt)
- [examples/plugin/system_plugin/CMakeLists.txt](https://github.com/gazebosim/gz-sim/blob/1f03fd8b5c61b68361dd5a8ea42532873eae810a/examples/plugin/system_plugin/CMakeLists.txt)
- [examples/standalone/acoustic_comms_demo/CMakeLists.txt](https://github.com/gazebosim/gz-sim/blob/1f03fd8b5c61b68361dd5a8ea42532873eae810a/examples/standalone/acoustic_comms_demo/CMakeLists.txt)
- [examples/standalone/comms/CMakeLists.txt](https://github.com/gazebosim/gz-sim/blob/1f03fd8b5c61b68361dd5a8ea42532873eae810a/examples/standalone/comms/CMakeLists.txt)
- [examples/standalone/custom_server/CMakeLists.txt](https://github.com/gazebosim/gz-sim/blob/1f03fd8b5c61b68361dd5a8ea42532873eae810a/examples/standalone/custom_server/CMakeLists.txt)

## 上游样例候选

- [examples/worlds/diff_drive.sdf](https://github.com/gazebosim/gz-sim/blob/1f03fd8b5c61b68361dd5a8ea42532873eae810a/examples/worlds/diff_drive.sdf)

## 上游测试候选

- [test/integration/diff_drive_system.cc](https://github.com/gazebosim/gz-sim/blob/1f03fd8b5c61b68361dd5a8ea42532873eae810a/test/integration/diff_drive_system.cc)
- [test/worlds/diff_drive.sdf](https://github.com/gazebosim/gz-sim/blob/1f03fd8b5c61b68361dd5a8ea42532873eae810a/test/worlds/diff_drive.sdf)
