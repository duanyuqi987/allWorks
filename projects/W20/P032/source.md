# P032 Unitree SDK2 源码学习记录

提交 be1afa825809fab7b0f1ebd42db6c25a6e080cdb。上游仓库提供 C++ 头文件、示例、x86_64 厂商静态库和配套 CycloneDDS 动态库。SDK 库内部实现覆盖范围以厂商可见接口和实际二进制行为为准。

1. HelloWorld 官方发布者初始化 ChannelFactory，在 TopicHelloWorld 每秒写出一个 HelloWorldData::Msg，内容为毫秒时间戳和固定字符串。Subscriber 的回调打印类型解码后的值。[发送入口](https://github.com/unitreerobotics/unitree_sdk2/blob/be1afa825809fab7b0f1ebd42db6c25a6e080cdb/example/helloworld/publisher.cpp#L10) · [接收入口](https://github.com/unitreerobotics/unitree_sdk2/blob/be1afa825809fab7b0f1ebd42db6c25a6e080cdb/example/helloworld/subscriber.cpp#L10)
2. ChannelPublisher 调用 ChannelFactory 创建实际 DDS 发布端，ChannelSubscriber 把回调注册到相同话题的订阅端。例程使用 DDS domain 0，课程把两端放在同一个只有 lo 的独立网络命名空间。[发布接口](https://github.com/unitreerobotics/unitree_sdk2/blob/be1afa825809fab7b0f1ebd42db6c25a6e080cdb/include/unitree/robot/channel/channel_publisher.hpp) · [订阅接口](https://github.com/unitreerobotics/unitree_sdk2/blob/be1afa825809fab7b0f1ebd42db6c25a6e080cdb/include/unitree/robot/channel/channel_subscriber.hpp)
3. CMake 从当前 CPU 架构的目录导入 Unitree SDK 并链接 ddsc、ddscxx。宿主 ROS 环境的同名库会影响动态链接。本次用 ldd 证实失败时两个 DDS 库来源不同，清除该次进程继承的搜索路径后两库均来自上游同包。[上游链接配置](https://github.com/unitreerobotics/unitree_sdk2/blob/be1afa825809fab7b0f1ebd42db6c25a6e080cdb/CMakeLists.txt#L37)
