# P010 QGroundControl 源码分析

选定官方 v5.0.8 的 `e0816c957602789200ae5ba0af45217f0f2f1db4` 与发布二进制对应。原始主分支快照另见 `checkout-initial.json`。

1. `main` 处理 AppImage 进程启动和自检模式。正常途径进入 Qt UI，UDP 链路工作线程在端口 14550 上监听数据，收到数据报后获得同一命名空间内的返回地址。 [程序入口](https://github.com/mavlink/qgroundcontrol/blob/e0816c957602789200ae5ba0af45217f0f2f1db4/src/main.cc#L87) [UDP 绑定](https://github.com/mavlink/qgroundcontrol/blob/e0816c957602789200ae5ba0af45217f0f2f1db4/src/Comms/UDPLink.cc#L334) [接收数据报](https://github.com/mavlink/qgroundcontrol/blob/e0816c957602789200ae5ba0af45217f0f2f1db4/src/Comms/UDPLink.cc#L445)
2. `MultiVehicleManager` 根据心跳识别自动驾驶仪、组件与机型，再把对象交给活动车辆管理。此次日志中的 `1 1 3 2` 分别是系统号、组件号、ArduPilot 固件与四旋翼类型。 [车辆创建](https://github.com/mavlink/qgroundcontrol/blob/e0816c957602789200ae5ba0af45217f0f2f1db4/src/Vehicle/MultiVehicleManager.cc#L133)
3. `VehicleLinkManager::_commLostCheck` 根据心跳时间判定所有链路是否失联。飞行工具栏使用相同状态决定显示断开按钮与红色 `Comms Lost`。 [心跳检测](https://github.com/mavlink/qgroundcontrol/blob/e0816c957602789200ae5ba0af45217f0f2f1db4/src/Vehicle/VehicleLinkManager.cc#L116) [断开提示](https://github.com/mavlink/qgroundcontrol/blob/e0816c957602789200ae5ba0af45217f0f2f1db4/src/QmlControls/FlyViewToolBar.qml#L79) [状态文字](https://github.com/mavlink/qgroundcontrol/blob/e0816c957602789200ae5ba0af45217f0f2f1db4/src/QmlControls/MainStatusIndicator.qml#L46)
