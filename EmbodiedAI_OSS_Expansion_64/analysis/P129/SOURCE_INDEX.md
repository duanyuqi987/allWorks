# P129 OpenQuadruped/spot_mini_mini 上游源码入口

固定提交 `c7e4905be176c63fa0e68a09c177b937e916fa60`，本次读取了 160 个实际检出文件。
Python 解析通过 79 个，失败 0 个。使用 Python 3.12.13。
本节是静态检查。执行官方案例、构建扩展和运行上游测试均以对应阶段的实测为准。

## 构建与环境清单

- [docs/Makefile](https://github.com/OpenQuadruped/spot_mini_mini/blob/c7e4905be176c63fa0e68a09c177b937e916fa60/docs/Makefile)
- [docs/requirements.txt](https://github.com/OpenQuadruped/spot_mini_mini/blob/c7e4905be176c63fa0e68a09c177b937e916fa60/docs/requirements.txt)
- [mini_ros/CMakeLists.txt](https://github.com/OpenQuadruped/spot_mini_mini/blob/c7e4905be176c63fa0e68a09c177b937e916fa60/mini_ros/CMakeLists.txt)
- [mini_ros/package.xml](https://github.com/OpenQuadruped/spot_mini_mini/blob/c7e4905be176c63fa0e68a09c177b937e916fa60/mini_ros/package.xml)
- [mini_ros/setup.py](https://github.com/OpenQuadruped/spot_mini_mini/blob/c7e4905be176c63fa0e68a09c177b937e916fa60/mini_ros/setup.py)
- [spot_real/Control/Teensy/SpotMiniMini/platformio.ini](https://github.com/OpenQuadruped/spot_mini_mini/blob/c7e4905be176c63fa0e68a09c177b937e916fa60/spot_real/Control/Teensy/SpotMiniMini/platformio.ini)

## 上游样例候选

当前检出范围内未发现。

## 上游测试候选

当前检出范围内未发现。

## 主要 Python 文件与入口符号

- [spotmicro/env_randomizer_base.py](https://github.com/OpenQuadruped/spot_mini_mini/blob/c7e4905be176c63fa0e68a09c177b937e916fa60/spotmicro/env_randomizer_base.py) · `EnvRandomizerBase`
- [spotmicro/heightfield.py](https://github.com/OpenQuadruped/spot_mini_mini/blob/c7e4905be176c63fa0e68a09c177b937e916fa60/spotmicro/heightfield.py) · `HeightField`
- [spotmicro/motor.py](https://github.com/OpenQuadruped/spot_mini_mini/blob/c7e4905be176c63fa0e68a09c177b937e916fa60/spotmicro/motor.py) · `MotorModel`
- [spotmicro/spot.py](https://github.com/OpenQuadruped/spot_mini_mini/blob/c7e4905be176c63fa0e68a09c177b937e916fa60/spotmicro/spot.py) · `MapToMinusPiToPi`、`Spot`
- [spotmicro/spot_env_randomizer.py](https://github.com/OpenQuadruped/spot_mini_mini/blob/c7e4905be176c63fa0e68a09c177b937e916fa60/spotmicro/spot_env_randomizer.py) · `SpotEnvRandomizer`
- [spotmicro/spot_gym_env.py](https://github.com/OpenQuadruped/spot_mini_mini/blob/c7e4905be176c63fa0e68a09c177b937e916fa60/spotmicro/spot_gym_env.py) · `convert_to_list`、`spotGymEnv`
- [spot_bullet/paper/GMBC_data_collector.py](https://github.com/OpenQuadruped/spot_mini_mini/blob/c7e4905be176c63fa0e68a09c177b937e916fa60/spot_bullet/paper/GMBC_data_collector.py) · `main`
- [spot_bullet/paper/GMBC_data_plotter.py](https://github.com/OpenQuadruped/spot_mini_mini/blob/c7e4905be176c63fa0e68a09c177b937e916fa60/spot_bullet/paper/GMBC_data_plotter.py) · `moving_average`、`extract_data_bounds`、`main`
- [spot_bullet/src/env_tester.py](https://github.com/OpenQuadruped/spot_mini_mini/blob/c7e4905be176c63fa0e68a09c177b937e916fa60/spot_bullet/src/env_tester.py) · `main`
- [spot_bullet/src/spot_ars.py](https://github.com/OpenQuadruped/spot_mini_mini/blob/c7e4905be176c63fa0e68a09c177b937e916fa60/spot_bullet/src/spot_ars.py) · `main`
- [spot_bullet/src/spot_ars_eval.py](https://github.com/OpenQuadruped/spot_mini_mini/blob/c7e4905be176c63fa0e68a09c177b937e916fa60/spot_bullet/src/spot_ars_eval.py) · `main`
- [spotmicro/GaitGenerator/Bezier.py](https://github.com/OpenQuadruped/spot_mini_mini/blob/c7e4905be176c63fa0e68a09c177b937e916fa60/spotmicro/GaitGenerator/Bezier.py) · `BezierGait`
