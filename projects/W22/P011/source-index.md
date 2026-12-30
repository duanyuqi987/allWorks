# P011 上游源码索引

课程周次 W22。真实提交为 f7534eb98499fbea9c93757dc1e4f2728f169f4c，Git 树有 2060 条文件或子模块记录。

[固定提交](https://github.com/mavlink/MAVSDK/tree/f7534eb98499fbea9c93757dc1e4f2728f169f4c) · [课程阅读要求](../../../inputs/EmbodiedAI_95_Labs_48Weeks/weeks/W22/P011_mavsdk/SOURCE_MAP.md)

以下入口来自该提交的文件树。调用链、可运行用例与测试结果见各项目验收记录。

## 课程提及路径

- [cpp/CMakeLists.txt](https://github.com/mavlink/MAVSDK/blob/f7534eb98499fbea9c93757dc1e4f2728f169f4c/cpp/CMakeLists.txt)
- [cpp/cmake/compiler_flags.cmake](https://github.com/mavlink/MAVSDK/blob/f7534eb98499fbea9c93757dc1e4f2728f169f4c/cpp/cmake/compiler_flags.cmake)
- [cpp/cmake/generate_embedded_xml.cmake](https://github.com/mavlink/MAVSDK/blob/f7534eb98499fbea9c93757dc1e4f2728f169f4c/cpp/cmake/generate_embedded_xml.cmake)
- [cpp/cmake/ios.toolchain.cmake](https://github.com/mavlink/MAVSDK/blob/f7534eb98499fbea9c93757dc1e4f2728f169f4c/cpp/cmake/ios.toolchain.cmake)
- [cpp/cmake/static_analyzers.cmake](https://github.com/mavlink/MAVSDK/blob/f7534eb98499fbea9c93757dc1e4f2728f169f4c/cpp/cmake/static_analyzers.cmake)
- [cpp/cmake/win-arm64-toolchain.cmake](https://github.com/mavlink/MAVSDK/blob/f7534eb98499fbea9c93757dc1e4f2728f169f4c/cpp/cmake/win-arm64-toolchain.cmake)
- [cpp/debian/.gitignore](https://github.com/mavlink/MAVSDK/blob/f7534eb98499fbea9c93757dc1e4f2728f169f4c/cpp/debian/.gitignore)
- [cpp/debian/compat](https://github.com/mavlink/MAVSDK/blob/f7534eb98499fbea9c93757dc1e4f2728f169f4c/cpp/debian/compat)
- [cpp/debian/control](https://github.com/mavlink/MAVSDK/blob/f7534eb98499fbea9c93757dc1e4f2728f169f4c/cpp/debian/control)
- [cpp/debian/copyright](https://github.com/mavlink/MAVSDK/blob/f7534eb98499fbea9c93757dc1e4f2728f169f4c/cpp/debian/copyright)
- [cpp/debian/libmavsdk-dev.install](https://github.com/mavlink/MAVSDK/blob/f7534eb98499fbea9c93757dc1e4f2728f169f4c/cpp/debian/libmavsdk-dev.install)
- [cpp/debian/libmavsdk0.install](https://github.com/mavlink/MAVSDK/blob/f7534eb98499fbea9c93757dc1e4f2728f169f4c/cpp/debian/libmavsdk0.install)

本类识别 1071 条。

## 依赖与许可证

- [LICENSE.md](https://github.com/mavlink/MAVSDK/blob/f7534eb98499fbea9c93757dc1e4f2728f169f4c/LICENSE.md)
- [README.md](https://github.com/mavlink/MAVSDK/blob/f7534eb98499fbea9c93757dc1e4f2728f169f4c/README.md)

本类识别 2 条。

## 官方示例线索

- [c/example/calibrate.c](https://github.com/mavlink/MAVSDK/blob/f7534eb98499fbea9c93757dc1e4f2728f169f4c/c/example/calibrate.c)
- [c/example/camera-client.c](https://github.com/mavlink/MAVSDK/blob/f7534eb98499fbea9c93757dc1e4f2728f169f4c/c/example/camera-client.c)
- [c/example/camera-server.c](https://github.com/mavlink/MAVSDK/blob/f7534eb98499fbea9c93757dc1e4f2728f169f4c/c/example/camera-server.c)
- [c/example/mission.c](https://github.com/mavlink/MAVSDK/blob/f7534eb98499fbea9c93757dc1e4f2728f169f4c/c/example/mission.c)
- [c/example/params.c](https://github.com/mavlink/MAVSDK/blob/f7534eb98499fbea9c93757dc1e4f2728f169f4c/c/example/params.c)
- [c/example/takeoff-and-land.c](https://github.com/mavlink/MAVSDK/blob/f7534eb98499fbea9c93757dc1e4f2728f169f4c/c/example/takeoff-and-land.c)
- [cpp/examples/arm_authorizer_server/arm_authorizer_server.cpp](https://github.com/mavlink/MAVSDK/blob/f7534eb98499fbea9c93757dc1e4f2728f169f4c/cpp/examples/arm_authorizer_server/arm_authorizer_server.cpp)
- [cpp/examples/autopilot_server/autopilot_server.cpp](https://github.com/mavlink/MAVSDK/blob/f7534eb98499fbea9c93757dc1e4f2728f169f4c/cpp/examples/autopilot_server/autopilot_server.cpp)
- [cpp/examples/battery/publish_battery.cpp](https://github.com/mavlink/MAVSDK/blob/f7534eb98499fbea9c93757dc1e4f2728f169f4c/cpp/examples/battery/publish_battery.cpp)
- [cpp/examples/battery/subscribe_battery.cpp](https://github.com/mavlink/MAVSDK/blob/f7534eb98499fbea9c93757dc1e4f2728f169f4c/cpp/examples/battery/subscribe_battery.cpp)
- [cpp/examples/calibrate/calibrate.cpp](https://github.com/mavlink/MAVSDK/blob/f7534eb98499fbea9c93757dc1e4f2728f169f4c/cpp/examples/calibrate/calibrate.cpp)
- [cpp/examples/callback_executor/callback_executor.cpp](https://github.com/mavlink/MAVSDK/blob/f7534eb98499fbea9c93757dc1e4f2728f169f4c/cpp/examples/callback_executor/callback_executor.cpp)

本类识别 105 条。

## 测试与持续集成线索

- [.github/workflows/docker-pr-cleanup.yml](https://github.com/mavlink/MAVSDK/blob/f7534eb98499fbea9c93757dc1e4f2728f169f4c/.github/workflows/docker-pr-cleanup.yml)
- [.github/workflows/docker.yml](https://github.com/mavlink/MAVSDK/blob/f7534eb98499fbea9c93757dc1e4f2728f169f4c/.github/workflows/docker.yml)
- [.github/workflows/docs_deploy.yml](https://github.com/mavlink/MAVSDK/blob/f7534eb98499fbea9c93757dc1e4f2728f169f4c/.github/workflows/docs_deploy.yml)
- [.github/workflows/fuzzing.yml](https://github.com/mavlink/MAVSDK/blob/f7534eb98499fbea9c93757dc1e4f2728f169f4c/.github/workflows/fuzzing.yml)
- [.github/workflows/kotlin.yml](https://github.com/mavlink/MAVSDK/blob/f7534eb98499fbea9c93757dc1e4f2728f169f4c/.github/workflows/kotlin.yml)
- [.github/workflows/linux.yml](https://github.com/mavlink/MAVSDK/blob/f7534eb98499fbea9c93757dc1e4f2728f169f4c/.github/workflows/linux.yml)
- [.github/workflows/macos.yml](https://github.com/mavlink/MAVSDK/blob/f7534eb98499fbea9c93757dc1e4f2728f169f4c/.github/workflows/macos.yml)
- [.github/workflows/pypi.yml](https://github.com/mavlink/MAVSDK/blob/f7534eb98499fbea9c93757dc1e4f2728f169f4c/.github/workflows/pypi.yml)
- [.github/workflows/windows.yml](https://github.com/mavlink/MAVSDK/blob/f7534eb98499fbea9c93757dc1e4f2728f169f4c/.github/workflows/windows.yml)
- [jni/jvm/test.sh](https://github.com/mavlink/MAVSDK/blob/f7534eb98499fbea9c93757dc1e4f2728f169f4c/jni/jvm/test.sh)
- [py/test/test_configuration.py](https://github.com/mavlink/MAVSDK/blob/f7534eb98499fbea9c93757dc1e4f2728f169f4c/py/test/test_configuration.py)
- [py/test/test_first_autopilot_async.py](https://github.com/mavlink/MAVSDK/blob/f7534eb98499fbea9c93757dc1e4f2728f169f4c/py/test/test_first_autopilot_async.py)

本类识别 28 条。
