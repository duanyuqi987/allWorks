# P032 官方案例复现

Unitree HelloWorld 在两次回环复跑中各收 5 条消息，无发布者时为零；上游 JSON 编解码样例通过。

SDK 使用本仓库 CycloneDDS 0.10.2 预编译库。清除运行进程继承的库路径后在仅有 lo 的网络命名空间执行，实体网络未参与测试。记录 SDK 上游示例目标与网络隔离命令。

~~~bash
cd /media/ps/lanyuebot/ThirdWorks/allWorks
bash projects/W20/P032/verify.sh
~~~

[官方运行命令](../../../runs/W20/P032/20261229T101145Z-official.TiQjF0/argv.sh) · [案例输出](../../../runs/W20/P032/20261229T101145Z-official.TiQjF0/stdout.log) · [课程测试命令](../../../runs/W20/P032/20261229T101154Z-contract.hnYEp5/argv.sh) · [部署证据](../../../runs/W20/P032/20261229T100859Z-build.yrct5o/stdout.log) · [上游测试](../../../runs/W20/P032/20261229T101324Z-upstream-test.1JV23r/stdout.log)
