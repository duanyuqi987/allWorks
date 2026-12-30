# P033 官方棋盘标定复现

本机 Ubuntu 22.04.5、Python 3.10.12，使用 opencv-python-headless 4.12.0.88 和 NumPy 2.2.6。发行构建仓库标签 88 的 opencv 子模块就是课程锁定的提交。[发行包子模块](https://github.com/opencv/opencv-python/tree/88) · [Python 发行包](https://pypi.org/project/opencv-python-headless/4.12.0.88/)

官方例程用 samples/python/calibrate.py。它仅在省略位置参数时对默认模式调用 glob，显式传入带通配符的字符串会被作为文件名读取。另外，从本版本仓库的 left01.jpg、left02.jpg、left04.jpg 探测到默认 4×6 未检出，9×6 可检出。课程启动器用排序后的 left??.jpg 文件名、9×6 内角点和单线程调用原版 main，避免在无窗口发行包上调用顶层 destroyAllWindows。每次运行输出 SHA-256、内参、畸变、角点可视化及去畸变图。[官方入口](https://github.com/opencv/opencv/blob/49486f61fb25722cbcf586b7f4320921d46fb38e/samples/python/calibrate.py)

~~~bash
cd /media/ps/lanyuebot/ThirdWorks/allWorks
bash projects/W05/P033/verify.sh
~~~

| 验证 | 结果 | 证据 |
| --- | --- | --- |
| 环境依赖 | pip check 通过 | [环境日志](../../../runs/W05/P033/20261229T094715Z-env.bEp8Vn/stdout.log) |
| 官方案例与独立复跑 | 两次均 13 帧成功，RMS 0.196235113 px，fx 532.78886421 px，fy 532.91351332 px | [运行一](../../../runs/W05/P033/20261229T095102Z-official.XBaL23/stdout.log) · [运行二](../../../runs/W05/P033/20261229T095103Z-official.o0PtSI/stdout.log) |
| 上游 Python 单测 | 两次各 3 项通过 | [测试日志](../../../runs/W05/P033/20261229T095103Z-upstream-test.aO0CA2/stderr.log) |
| 课程回归 | 两次各 2 项通过，缺图诊断退出码 2 | [测试日志](../../../runs/W05/P033/20261229T095104Z-contract.TrCI6W/stderr.log) |
| 首轮原生参数 | 默认角点规格导致有效图像数为零 | [失败日志](../../../runs/W05/P033/20261229T094734Z-official.NxjKGc/stderr.log) |
