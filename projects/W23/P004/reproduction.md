# P004 INAV Configurator-only SITL复现

Ruby 3.0.2 配置生成器及 GCC 12.3 用户态构建。使用上游发布的 SITL CMake 开关。代码、EEPROM 和仿真记录均在课程目录。

## 复跑

~~~bash
cd /media/ps/lanyuebot/ThirdWorks/allWorks
bash tools/run-check.sh W23 P004 build 450 -- bash "$PWD/projects/W23/P004/build.sh"
bash tools/run-check.sh W23 P004 official 45 -- unshare --user --map-root-user --net --kill-child bash "$PWD/projects/W23/P004/run-sitl.sh"
~~~

读取到 INAV 10.0.0 的变种和版本。未知只读命令得到 MSP 错误应答，后端仍能退出清理。CTest 674 项通过。

本例支撑配置链路，外部物理仿真状态需要 X-Plane 或 RealFlight 的单独运行。

| 阶段 | 命令 | 日志 |
| --- | --- | --- |
| 依赖 | [复跑命令](../../../runs/W23/P004/20261230T014054Z-env.Zqn5hh/argv.sh) | [原始日志](../../../runs/W23/P004/20261230T014054Z-env.Zqn5hh/stdout.log) |
| 构建 | [复跑命令](../../../runs/W23/P004/20261230T014054Z-build.py1EUD/argv.sh) | [原始日志](../../../runs/W23/P004/20261230T014054Z-build.py1EUD/stdout.log) |
| 原版仿真 | [复跑命令](../../../runs/W23/P004/20261230T014721Z-official.828Xo9/argv.sh) | [原始日志](../../../runs/W23/P004/20261230T014721Z-official.828Xo9/stdout.log) |
| CTest | [复跑命令](../../../runs/W23/P004/20261230T014250Z-upstream-test.rfPrjx/argv.sh) | [原始日志](../../../runs/W23/P004/20261230T014250Z-upstream-test.rfPrjx/stdout.log) |
| 错误应答 | [复跑命令](../../../runs/W23/P004/20261230T014722Z-contract.mbedhe/argv.sh) | [原始日志](../../../runs/W23/P004/20261230T014722Z-contract.mbedhe/stdout.log) |
