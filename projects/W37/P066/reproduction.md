# P066 官方案例复现

官方 StateGraph 的 interrupt/resume 在本地运行，两个线程检查点隔离；上游 24 项和课程 2 项通过。

执行最小状态图与官方 InMemorySaver、interrupt、Command 接口。测试恢复状态、完成节点以及不同 thread_id 的隔离。

[官方运行命令](../../../runs/W37/P066/20261229T102111Z-official.UibZOe/argv.sh) · [案例输出](../../../runs/W37/P066/20261229T102111Z-official.UibZOe/stdout.log) · [课程测试命令](../../../runs/W37/P066/20261229T102112Z-contract.ruG6RM/argv.sh) · [部署证据](../../../runs/W37/P066/20261229T101651Z-env.yaxzDy/stdout.log) · [上游测试](../../../runs/W37/P066/20261229T102245Z-upstream-test.Ttpbk0/stdout.log)
