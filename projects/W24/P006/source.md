# P006 ESP-Drone 源码分析

源码固定在 `9d5a4f85199ea056f40472b2248e10dcb6988b5c`。同一仓库把 Crazyflie 飞控算法以组件形式链接到 Espressif 的硬件平台。

1. 根 CMake 列出 Crazyflie 核心、板卡、传感器和 DSP 组件，最终调用 IDF 的 project 入口并检查 5.5 或 6.1 版本。上游持续集成按 IDF 版本和目标芯片分别生成固件。 [构建依赖](https://github.com/espressif/esp-drone/blob/9d5a4f85199ea056f40472b2248e10dcb6988b5c/CMakeLists.txt#L7) [官方构建工作流](https://github.com/espressif/esp-drone/blob/9d5a4f85199ea056f40472b2248e10dcb6988b5c/.github/workflows/build_project.yml#L47)
2. `app_main` 配置运行环境并调用 `systemLaunch`，后者创建 FreeRTOS 的系统任务。系统代码收集设备自检结果后驱动后续线程。 [应用入口](https://github.com/espressif/esp-drone/blob/9d5a4f85199ea056f40472b2248e10dcb6988b5c/main/main.c#L36) [系统初始化](https://github.com/espressif/esp-drone/blob/9d5a4f85199ea056f40472b2248e10dcb6988b5c/components/core/crazyflie/modules/src/system.c#L93)
3. PID 的比例项取当前误差，微分项可选二阶低通，积分项及总输出分别限幅，`pidReset` 清理历史状态。该数值路径可直接链接上游 C 文件在主机验证。 [PID 实现](https://github.com/espressif/esp-drone/blob/9d5a4f85199ea056f40472b2248e10dcb6988b5c/components/core/crazyflie/modules/src/pid.c#L56) [低通实现](https://github.com/espressif/esp-drone/blob/9d5a4f85199ea056f40472b2248e10dcb6988b5c/components/core/crazyflie/utils/src/filter.c#L65)

ESP32-P4 的上游默认配置选择 `TARGET_PORTABLE_SAFE` 和 `TRANSPORT_NONE`，将分区表移到 `0x10000`。`systemTask` 在该配置下执行诊断自检并进入 `workerLoop`，估计器和稳定器初始化位于另一条板卡代码路径。板上自检、传感器、通信和飞行各自需要运行证据。 [P4 默认配置](https://github.com/espressif/esp-drone/blob/9d5a4f85199ea056f40472b2248e10dcb6988b5c/sdkconfig.defaults.esp32p4) [诊断分支](https://github.com/espressif/esp-drone/blob/9d5a4f85199ea056f40472b2248e10dcb6988b5c/components/core/crazyflie/modules/src/system.c#L196)
