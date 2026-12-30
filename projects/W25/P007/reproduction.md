# P007 ExpressLRS 主机目标复现

Ubuntu 22.04.5 x86_64 中以独立虚拟环境部署 PlatformIO 6.1.19，上游 `native` 目标从副本构建。glibc 2.35 的字符串接口缺口由系统 `libbsd` 补齐，运行脚本保留上游宏和 C++ 标准选项。源码使用 GPL-3.0，此次只使用上游测试向量。测试进程在独立网络命名空间中运行，覆盖主机算法。

~~~bash
cd /media/ps/lanyuebot/ThirdWorks/allWorks
bash tools/run-check.sh W25 P007 env 480 -- bash "$PWD/projects/W25/P007/setup.sh"
for scope in test_fifo test_telemetry; do
  bash tools/run-check.sh W25 P007 contract 180 -- unshare --user --map-root-user --net --kill-child bash "$PWD/projects/W25/P007/native-tests.sh" -f "$scope"
done
bash tools/run-check.sh W25 P007 upstream-test 240 -- unshare --user --map-root-user --net --kill-child bash "$PWD/projects/W25/P007/native-tests.sh"
~~~

| 阶段 | 实跑结果 | 证据 |
| --- | --- | --- |
| 部署 | PlatformIO 6.1.19 本地环境可用 | [日志](../../../runs/W25/P007/20261230T014529Z-env.h2BDop/stdout.log) |
| 官方 FIFO 案例 | 空队列、越界和环绕等 8 项通过 | [日志](../../../runs/W25/P007/20261230T015509Z-official.mM2kCR/stdout.log) |
| 上游全量 native 测试 | 254 项通过，17.57 秒 | [日志](../../../runs/W25/P007/20261230T015203Z-upstream-test.BvPQvV/stdout.log) |
| 课程断言 | 遥测锁和输入异常等 14 项通过 | [日志](../../../runs/W25/P007/20261230T015509Z-contract.FODORG/stdout.log) |
