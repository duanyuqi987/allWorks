# P002 ArduCopter 主机仿真

工作站使用 Python 3.10.12、GCC 12.3 和 Waf 编译锁定源码的 `sitl/bin/arducopter`。工作区隔离的 Python 环境提供 MAVLink 解析和生成依赖。必要 Git 子模块由上游 Git 对象固定。

## 复跑

~~~bash
cd /media/ps/lanyuebot/ThirdWorks/allWorks
bash tools/run-check.sh W22 P002 env 320 -- bash "$PWD/projects/W22/P002/setup.sh"
bash tools/run-check.sh W22 P002 build 1760 -- bash "$PWD/projects/W22/P002/build.sh"
bash tools/run-check.sh W22 P002 official 55 -- unshare --user --map-root-user --net --kill-child bash "$PWD/projects/W22/P002/run-sitl.sh"
bash tools/run-check.sh W22 P002 contract 55 -- unshare --user --map-root-user --net --kill-child bash "$PWD/projects/W22/P002/run-sitl.sh" --gps-disabled
~~~

| 验收 | 指标 | 日志 |
| --- | --- | --- |
| 官方 ArduCopter SITL 内置模型 | 12 条有限姿态。启动毫秒从 2462 到 3564。GPS fix 最高 6。 | [运行结果](../../../runs/W22/P002/20261230T014330Z-official.Y8Ol6j/stdout.log) · [参数与二进制摘要](../../../runs/W22/P002/20261230T014330Z-official.Y8Ol6j/inputs.sha256) |
| 禁用模拟 GPS | 姿态仍得到 12 条前进的仿真时间戳，GPS fix 最高 1。 | [边界结果](../../../runs/W22/P002/20261230T014529Z-contract.d8rsYD/stdout.log) |
| 上游 AP_Math | 4 组 30 项通过。 | [上游结果](../../../runs/W22/P002/20261230T014330Z-upstream-test.aHctMj/stdout.log) · [测试命令](../../../runs/W22/P002/20261230T014330Z-upstream-test.aHctMj/argv.sh) |

运行范围是回环中的未解锁仿真状态观测。飞行中估计器告警与位置保持的变化需要单独的仿真用例。 [官方入门](https://ardupilot.org/dev/docs/using-sitl-for-ardupilot-testing.html) · [源码许可](https://github.com/ArduPilot/ardupilot/blob/c48f309951ac40de8e596585094d78eda64bd524/COPYING.txt) · [子模块清单](../../../runs/W22/P002/20261230T013859Z-env.HnQcsW/submodules.txt)
