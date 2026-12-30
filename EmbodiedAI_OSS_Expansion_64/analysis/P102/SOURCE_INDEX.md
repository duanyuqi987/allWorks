# P102 cyberbotics/webots 上游源码入口

固定提交 `c6793d8f7230a311c4bc2a3101d9f1a8bc0aa01b`，本次读取了 160 个实际检出文件。
Python 解析通过 1 个，失败 0 个。使用 Python 3.12.13。
本节是静态检查。执行官方案例、构建扩展和运行上游测试均以对应阶段的实测为准。

## 构建与环境清单

- [Makefile](https://github.com/cyberbotics/webots/blob/c6793d8f7230a311c4bc2a3101d9f1a8bc0aa01b/Makefile)
- [docs/src/Makefile](https://github.com/cyberbotics/webots/blob/c6793d8f7230a311c4bc2a3101d9f1a8bc0aa01b/docs/src/Makefile)
- [docs/src/dia/Makefile](https://github.com/cyberbotics/webots/blob/c6793d8f7230a311c4bc2a3101d9f1a8bc0aa01b/docs/src/dia/Makefile)
- [docs/src/math/Makefile](https://github.com/cyberbotics/webots/blob/c6793d8f7230a311c4bc2a3101d9f1a8bc0aa01b/docs/src/math/Makefile)
- [docs/src/svg/Makefile](https://github.com/cyberbotics/webots/blob/c6793d8f7230a311c4bc2a3101d9f1a8bc0aa01b/docs/src/svg/Makefile)
- [projects/Makefile](https://github.com/cyberbotics/webots/blob/c6793d8f7230a311c4bc2a3101d9f1a8bc0aa01b/projects/Makefile)
- [projects/default/Makefile](https://github.com/cyberbotics/webots/blob/c6793d8f7230a311c4bc2a3101d9f1a8bc0aa01b/projects/default/Makefile)
- [projects/default/controllers/braitenberg/Makefile](https://github.com/cyberbotics/webots/blob/c6793d8f7230a311c4bc2a3101d9f1a8bc0aa01b/projects/default/controllers/braitenberg/Makefile)
- [projects/default/libraries/vehicle/Makefile](https://github.com/cyberbotics/webots/blob/c6793d8f7230a311c4bc2a3101d9f1a8bc0aa01b/projects/default/libraries/vehicle/Makefile)
- [projects/humans/Makefile](https://github.com/cyberbotics/webots/blob/c6793d8f7230a311c4bc2a3101d9f1a8bc0aa01b/projects/humans/Makefile)
- [projects/languages/Makefile](https://github.com/cyberbotics/webots/blob/c6793d8f7230a311c4bc2a3101d9f1a8bc0aa01b/projects/languages/Makefile)
- [projects/languages/cpp/controllers/Makefile](https://github.com/cyberbotics/webots/blob/c6793d8f7230a311c4bc2a3101d9f1a8bc0aa01b/projects/languages/cpp/controllers/Makefile)
- [projects/languages/java/controllers/Makefile](https://github.com/cyberbotics/webots/blob/c6793d8f7230a311c4bc2a3101d9f1a8bc0aa01b/projects/languages/java/controllers/Makefile)
- [projects/languages/matlab/controllers/Makefile](https://github.com/cyberbotics/webots/blob/c6793d8f7230a311c4bc2a3101d9f1a8bc0aa01b/projects/languages/matlab/controllers/Makefile)

## 上游样例候选

- [projects/samples/devices/controllers/position_sensor/position_sensor.c](https://github.com/cyberbotics/webots/blob/c6793d8f7230a311c4bc2a3101d9f1a8bc0aa01b/projects/samples/devices/controllers/position_sensor/position_sensor.c)
- [projects/samples/devices/controllers/position_sensor/position_sensor.py](https://github.com/cyberbotics/webots/blob/c6793d8f7230a311c4bc2a3101d9f1a8bc0aa01b/projects/samples/devices/controllers/position_sensor/position_sensor.py)
- [projects/samples/devices/worlds/position_sensor.wbt](https://github.com/cyberbotics/webots/blob/c6793d8f7230a311c4bc2a3101d9f1a8bc0aa01b/projects/samples/devices/worlds/position_sensor.wbt)

## 上游测试候选

当前检出范围内未发现。
