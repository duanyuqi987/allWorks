# P005 Crazyflie 固件主机轨迹仿真复现

Ubuntu 22.04.5 的 Python 3.10、SWIG 4.0.2 与 GCC 12.3 编译 Crazyflie 原生绑定。使用上游 cf2_defconfig，并用同一 Kbuild 的 silentoldconfig 生成绑定所需头文件。

## 复跑

~~~bash
cd /media/ps/lanyuebot/ThirdWorks/allWorks
bash tools/run-check.sh W24 P005 env 480 -- bash "$PWD/projects/W24/P005/setup.sh"
bash tools/run-check.sh W24 P005 official 50 -- bash "$PWD/projects/W24/P005/run-native.sh"
~~~

上游 Python 23 项通过。原版绑定的两秒、1 m 轨迹得到终点 z=1.0 m，末端三个速度分量均为 0。规划过程中重复请求得到拒绝。

此处覆盖控制原语在主机上的仿真求值。

| 阶段 | 命令 | 日志 |
| --- | --- | --- |
| 绑定构建 | [复跑命令](../../../runs/W24/P005/20261230T014932Z-env.5JIuVV/argv.sh) | [原始日志](../../../runs/W24/P005/20261230T014932Z-env.5JIuVV/stdout.log) |
| 官方目标 | [复跑命令](../../../runs/W24/P005/20261230T015244Z-official.dZSOK8/argv.sh) | [原始日志](../../../runs/W24/P005/20261230T015244Z-official.dZSOK8/stdout.log) |
| 上游测试 | [复跑命令](../../../runs/W24/P005/20261230T015042Z-upstream-test.FS4DNS/argv.sh) | [原始日志](../../../runs/W24/P005/20261230T015042Z-upstream-test.FS4DNS/stdout.log) |
| 重复请求 | [复跑命令](../../../runs/W24/P005/20261230T015244Z-contract.9p5fnF/argv.sh) | [原始日志](../../../runs/W24/P005/20261230T015244Z-contract.9p5fnF/stdout.log) |
