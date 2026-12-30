# P046 官方案例复现

官方立体数据库重放得到 37 个节点和 2 次全局回环；SQLite 完整性通过，上游 91 项通过、6 项 g2o 相关跳过。

以当前编译器、系统 OpenCV/PCL 和系统 GTest 构建。初始构建显式设为 C++17 并修正 GTest 来源。官方 robust_graph_optimization_stereo.db 用 rtabmap-reprocess -default -skip 2 重放，产出独立数据库。

[官方运行命令](../../../runs/W12/P046/20261229T101555Z-official.bASY1A/argv.sh) · [案例输出](../../../runs/W12/P046/20261229T101555Z-official.bASY1A/stdout.log) · [课程测试命令](../../../runs/W12/P046/20261229T101950Z-contract.Y7JpAP/argv.sh) · [部署证据](../../../runs/W12/P046/20261229T101711Z-build.vQVNO9/stdout.log) · [上游测试](../../../runs/W12/P046/20261229T101859Z-upstream-test.HYKU8I/stdout.log)
