# P046 源码学习记录

上游提交 d9af94e189bb6b66ace541aed1c9898f058a6cf1。

- 处理器按数据库帧回放并持久化新节点及回环，-skip 2 每三帧处理一帧。 [tools/Reprocess/main.cpp:229](https://github.com/introlab/rtabmap/blob/d9af94e189bb6b66ace541aed1c9898f058a6cf1/tools/Reprocess/main.cpp#L229)

- 全局回环链接在图中按两个方向保存，四条记录对应两次回环。 [corelib/include/rtabmap/core/Link.h:66](https://github.com/introlab/rtabmap/blob/d9af94e189bb6b66ace541aed1c9898f058a6cf1/corelib/include/rtabmap/core/Link.h#L66)

- 图测试覆盖图约束与变换。配置关闭可选 g2o，g2o 格式测试在证据中明示跳过。 [corelib/test/test_graph.cpp:112](https://github.com/introlab/rtabmap/blob/d9af94e189bb6b66ace541aed1c9898f058a6cf1/corelib/test/test_graph.cpp#L112)
