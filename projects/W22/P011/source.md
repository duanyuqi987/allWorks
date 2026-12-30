# P011 MAVSDK 原生异步发现源码

提交 `f58565492ef8fe1e0080e1101d40f775919204d5`。

1. 官方示例通过 udpin 创建回环接收端，再等待飞控发现。课程调用其中只读发现和姿态订阅。 [docs/en/python/quickstart.md:51](https://github.com/mavlink/MAVSDK/blob/f58565492ef8fe1e0080e1101d40f775919204d5/docs/en/python/quickstart.md#L51)
2. 异步包装把连接工作提交到独立调用线程，保留 asyncio 的调度。 [py/mavsdk/mavsdk/asyncio/mavsdk.py:71](https://github.com/mavlink/MAVSDK/blob/f58565492ef8fe1e0080e1101d40f775919204d5/py/mavsdk/mavsdk/asyncio/mavsdk.py#L71)
3. first_autopilot 监听新系统和超时，只有出现飞控组件才返回句柄。 [py/mavsdk/mavsdk/asyncio/mavsdk.py:118](https://github.com/mavlink/MAVSDK/blob/f58565492ef8fe1e0080e1101d40f775919204d5/py/mavsdk/mavsdk/asyncio/mavsdk.py#L118)
4. 上游测试验证无对端超时、自动取消订阅以及连接设备出现后的发现。 [py/test/test_first_autopilot_async.py:69](https://github.com/mavlink/MAVSDK/blob/f58565492ef8fe1e0080e1101d40f775919204d5/py/test/test_first_autopilot_async.py#L69)
