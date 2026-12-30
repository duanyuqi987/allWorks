# P116 iit-DLSLab/Quadruped-PyMPC 上游源码入口

固定提交 `796d6985d044288651d459ee8552857ad152a279`，本次读取了 63 个实际检出文件。
Python 解析通过 54 个，失败 0 个。使用 Python 3.12.13。
本节是静态检查。执行官方案例、构建扩展和运行上游测试均以对应阶段的实测为准。

## 构建与环境清单

- [pyproject.toml](https://github.com/iit-DLSLab/Quadruped-PyMPC/blob/796d6985d044288651d459ee8552857ad152a279/pyproject.toml)
- [ros2/msgs_ws/src/dls2_interface/CMakeLists.txt](https://github.com/iit-DLSLab/Quadruped-PyMPC/blob/796d6985d044288651d459ee8552857ad152a279/ros2/msgs_ws/src/dls2_interface/CMakeLists.txt)
- [ros2/msgs_ws/src/dls2_interface/package.xml](https://github.com/iit-DLSLab/Quadruped-PyMPC/blob/796d6985d044288651d459ee8552857ad152a279/ros2/msgs_ws/src/dls2_interface/package.xml)
- [ros2/msgs_ws/src/unitree_go/CMakeLists.txt](https://github.com/iit-DLSLab/Quadruped-PyMPC/blob/796d6985d044288651d459ee8552857ad152a279/ros2/msgs_ws/src/unitree_go/CMakeLists.txt)
- [ros2/msgs_ws/src/unitree_go/package.xml](https://github.com/iit-DLSLab/Quadruped-PyMPC/blob/796d6985d044288651d459ee8552857ad152a279/ros2/msgs_ws/src/unitree_go/package.xml)

## 上游样例候选

当前检出范围内未发现。

## 上游测试候选

当前检出范围内未发现。

## 主要 Python 文件与入口符号

- [quadruped_pympc/quadruped_pympc_wrapper.py](https://github.com/iit-DLSLab/Quadruped-PyMPC/blob/796d6985d044288651d459ee8552857ad152a279/quadruped_pympc/quadruped_pympc_wrapper.py) · `QuadrupedPyMPC_Wrapper`
- [ros2/console.py](https://github.com/iit-DLSLab/Quadruped-PyMPC/blob/796d6985d044288651d459ee8552857ad152a279/ros2/console.py) · `Console`
- [ros2/run_controller.py](https://github.com/iit-DLSLab/Quadruped-PyMPC/blob/796d6985d044288651d459ee8552857ad152a279/ros2/run_controller.py) · `Quadruped_PyMPC_Node`、`create_executor`、`main`
- [ros2/run_simulator.py](https://github.com/iit-DLSLab/Quadruped-PyMPC/blob/796d6985d044288651d459ee8552857ad152a279/ros2/run_simulator.py) · `Simulator_Node`、`create_executor`、`main`
- [simulation/simulation.py](https://github.com/iit-DLSLab/Quadruped-PyMPC/blob/796d6985d044288651d459ee8552857ad152a279/simulation/simulation.py) · `run_simulation`、`collate_obs`
- [quadruped_pympc/helpers/early_stance_detector.py](https://github.com/iit-DLSLab/Quadruped-PyMPC/blob/796d6985d044288651d459ee8552857ad152a279/quadruped_pympc/helpers/early_stance_detector.py) · `EarlyStanceDetector`
- [quadruped_pympc/helpers/foothold_reference_generator.py](https://github.com/iit-DLSLab/Quadruped-PyMPC/blob/796d6985d044288651d459ee8552857ad152a279/quadruped_pympc/helpers/foothold_reference_generator.py) · `FootholdReferenceGenerator`
- [quadruped_pympc/helpers/late_touchdown_controller.py](https://github.com/iit-DLSLab/Quadruped-PyMPC/blob/796d6985d044288651d459ee8552857ad152a279/quadruped_pympc/helpers/late_touchdown_controller.py) · `LateTouchdownController`
- [quadruped_pympc/helpers/periodic_gait_generator.py](https://github.com/iit-DLSLab/Quadruped-PyMPC/blob/796d6985d044288651d459ee8552857ad152a279/quadruped_pympc/helpers/periodic_gait_generator.py) · `PeriodicGaitGenerator`
- [quadruped_pympc/helpers/periodic_gait_generator_jax.py](https://github.com/iit-DLSLab/Quadruped-PyMPC/blob/796d6985d044288651d459ee8552857ad152a279/quadruped_pympc/helpers/periodic_gait_generator_jax.py) · `PeriodicGaitGeneratorJax`、`Gait`
- [quadruped_pympc/helpers/quadruped_utils.py](https://github.com/iit-DLSLab/Quadruped-PyMPC/blob/796d6985d044288651d459ee8552857ad152a279/quadruped_pympc/helpers/quadruped_utils.py) · `GaitType`、`plot_swing_mujoco`、`check_zmp_constraint_satisfaction`
- [quadruped_pympc/helpers/reference_modulator.py](https://github.com/iit-DLSLab/Quadruped-PyMPC/blob/796d6985d044288651d459ee8552857ad152a279/quadruped_pympc/helpers/reference_modulator.py) · `ReferenceModulator`
