# P004 INAV Configurator-only SITL源码

提交 `2f0d231b12543fce8f1af7d49cadb72b33b456f0`。

1. 不传外部模拟器时使用上游 Configurator-only 模式。 [docs/SITL/SITL.md:144](https://github.com/iNavFlight/inav/blob/2f0d231b12543fce8f1af7d49cadb72b33b456f0/docs/SITL/SITL.md#L144)
2. SITL 启动配置将 MSP 设至默认串口索引。实测原版映射中 TCP 5761 回应，文档通用示例 TCP 5760 接受连接但没有回应本次请求。 [src/main/target/SITL/config.c:24](https://github.com/iNavFlight/inav/blob/2f0d231b12543fce8f1af7d49cadb72b33b456f0/src/main/target/SITL/config.c#L24)
3. 控制器处理只读固件变种与版本命令。课程检查 MSP 字节校验和字段长度。 [src/main/fc/fc_msp.c:484](https://github.com/iNavFlight/inav/blob/2f0d231b12543fce8f1af7d49cadb72b33b456f0/src/main/fc/fc_msp.c#L484)
4. 上游测试验证任务范围外的航点索引被拒绝。 [src/test/unit/navigation_waypoint_logic_unittest.cc:27](https://github.com/iNavFlight/inav/blob/2f0d231b12543fce8f1af7d49cadb72b33b456f0/src/test/unit/navigation_waypoint_logic_unittest.cc#L27)
