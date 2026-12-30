# P007 ExpressLRS 源码分析

源码固定在 `4d7e86cbf0b5f872937e81d8bad69171263b1b16`。主机目标以普通 C++ 编译固件中的可移植模块。本文跟踪 FIFO 和遥测两个数据边界。

1. `platformio.ini` 的 `[env:native]` 启用 `UNIT_TEST` 和 `TARGET_NATIVE`，并明确原生目标中编译的固件源文件。 [构建入口](https://github.com/ExpressLRS/ExpressLRS/blob/4d7e86cbf0b5f872937e81d8bad69171263b1b16/src/platformio.ini#L18)
2. FIFO 的 `ensure` 只在容量足够时保留已有数据，`skip` 对跳过长度和环绕位置进行边界处理。两者决定制作帧或丢弃已消费数据时是否还能维持队列计数。 [容量检查](https://github.com/ExpressLRS/ExpressLRS/blob/4d7e86cbf0b5f872937e81d8bad69171263b1b16/src/lib/FIFO/FIFO.h#L289) [移动读指针](https://github.com/ExpressLRS/ExpressLRS/blob/4d7e86cbf0b5f872937e81d8bad69171263b1b16/src/lib/FIFO/FIFO.h#L336)
3. 上游 FIFO 用例覆盖保证容量的条件与空队列。遥测用例把帧送入模拟缓冲，检查正在读取的帧受保护，以及输入异常后的恢复路径。 [FIFO 用例](https://github.com/ExpressLRS/ExpressLRS/blob/4d7e86cbf0b5f872937e81d8bad69171263b1b16/src/test/test_fifo/test_fifo.cpp#L81) [遥测用例](https://github.com/ExpressLRS/ExpressLRS/blob/4d7e86cbf0b5f872937e81d8bad69171263b1b16/src/test/test_telemetry/test_telemetry.cpp#L152)
