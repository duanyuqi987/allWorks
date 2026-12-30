# P009 OpenHD 地面后端源码分析

源码固定在 `368f636e6de3c8b776d62b1ab5d96cd8d1164bd8`。本次使用上游可移植地面后端的 UDP 接口和主机测试。

1. `OPENHD_PORTABLE_GROUND` 将上游根构建转入 `platform/ground`。地面程序链接 UDP 和地面配置模块，回环、参数帮助与接收工作线程均注册为 CTest 目标。 [根构建](https://github.com/OpenHD/OpenHD/blob/368f636e6de3c8b776d62b1ab5d96cd8d1164bd8/OpenHD/CMakeLists.txt#L16) [测试目标](https://github.com/OpenHD/OpenHD/blob/368f636e6de3c8b776d62b1ab5d96cd8d1164bd8/OpenHD/platform/ground/CMakeLists.txt#L87)
2. `UDPForwarder` 建立 IPv4 数据报 socket，发送路径把长度和目标地址直接交给 `sendto`，回环测试对两种长度及接收器生命周期逐一断言。 [发送路径](https://github.com/OpenHD/OpenHD/blob/368f636e6de3c8b776d62b1ab5d96cd8d1164bd8/OpenHD/ohd_common/src/openhd_udp.cpp#L50) [回环用例](https://github.com/OpenHD/OpenHD/blob/368f636e6de3c8b776d62b1ab5d96cd8d1164bd8/OpenHD/platform/ground/test_udp.cpp#L28)
