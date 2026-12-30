# P062 Pipecat 心跳与帧边界复现

Python 3.12 独立环境从锁定源码安装。运行原版 observability-heartbeats 示例，处理器吞掉心跳帧，工作进程按官方 10 s 阈值触发超时回调。运行器在收到这一回调后结束本次示例进程。 [官方样例](https://github.com/pipecat-ai/pipecat/blob/7d96b511273d93a84ba1a1c762a89ea3a70477e1/examples/observability/observability-heartbeats.py#L18)

~~~bash
cd /media/ps/lanyuebot/ThirdWorks/allWorks
bash projects/W35/P062/verify.sh
bash projects/W35/P062/verify.sh upstream-test
bash projects/W35/P062/verify.sh contract
~~~

官方心跳故障信号成功出现。选定上游管线套件 59 项与 4 个子测试通过。课程对照保留两条有序文本，过滤一条非目标数据帧，并保留显式结束帧。

## 本次验收证据

| 阶段 | 命令 | 输出 | 退出码 |
| --- | --- | --- | --- |
| 环境 | [命令](../../../runs/W35/P062/20261230T013805Z-env.h3v6zW/argv.sh) | [输出](../../../runs/W35/P062/20261230T013805Z-env.h3v6zW/python.txt) | [退出码](../../../runs/W35/P062/20261230T013805Z-env.h3v6zW/exit-code.txt) |
| 官方案例 | [命令](../../../runs/W35/P062/20261230T014300Z-official.tMrc99/argv.sh) | [输出](../../../runs/W35/P062/20261230T014300Z-official.tMrc99/stdout.log) | [退出码](../../../runs/W35/P062/20261230T014300Z-official.tMrc99/exit-code.txt) |
| 上游测试 | [命令](../../../runs/W35/P062/20261230T014009Z-upstream-test.exvii7/argv.sh) | [输出](../../../runs/W35/P062/20261230T014009Z-upstream-test.exvii7/stdout.log) | [退出码](../../../runs/W35/P062/20261230T014009Z-upstream-test.exvii7/exit-code.txt) |
| 课程断言 | [命令](../../../runs/W35/P062/20261230T014408Z-contract.VRTFys/argv.sh) | [输出](../../../runs/W35/P062/20261230T014408Z-contract.VRTFys/metrics.json) | [退出码](../../../runs/W35/P062/20261230T014408Z-contract.VRTFys/exit-code.txt) |
