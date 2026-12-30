# P003 Betaflight 源码调用链

锁定提交 `bd0a31fe2c9b3d4e1ee1aed291ba9da4394c2c13`，使用原版 POSIX SITL 以及上游自带的飞行保护测试程序。

1. `udpThread` 在 SITL UDP 上接收 FDM 报文，按长度判断后兼容不同版本的仿真字段，并调用状态更新。 [输入线程](https://github.com/betaflight/betaflight/blob/bd0a31fe2c9b3d4e1ee1aed291ba9da4394c2c13/src/platform/SIMULATOR/sitl.c#L625)
2. `updateState` 从报文处理姿态、传感器和仿真时间。测试程序以 ENU 米坐标保存合成运动状态，用简单动力学反馈飞控，飞控内部仍通过自己的控制和保护代码推进。 [状态更新](https://github.com/betaflight/betaflight/blob/bd0a31fe2c9b3d4e1ee1aed291ba9da4394c2c13/src/platform/SIMULATOR/sitl.c#L354)
3. 基线测试在虚拟 GPS 和遥控状态就绪后进入相关模式。缺少模拟遥控帧的用例判定保护标志和任务退出。 [基线入口](https://github.com/betaflight/betaflight/blob/bd0a31fe2c9b3d4e1ee1aed291ba9da4394c2c13/src/test/sitl/sitl_harness.py#L1208) · [丢帧断言](https://github.com/betaflight/betaflight/blob/bd0a31fe2c9b3d4e1ee1aed291ba9da4394c2c13/src/test/sitl/sitl_harness.py#L1536)
4. 独立主机测试为模拟器电压、电流和无效输入提供数值与边界断言。 [输入边界单测](https://github.com/betaflight/betaflight/blob/bd0a31fe2c9b3d4e1ee1aed291ba9da4394c2c13/src/test/unit/sitl_sensors_unittest.cc#L69)
