# P115 loco-3d/crocoddyl 上游源码入口

固定提交 `1f691f05361e3778a51bf0a2237ce011299a5e01`，本次读取了 160 个实际检出文件。
Python 解析通过 69 个，失败 0 个。使用 Python 3.12.13。
本节是静态检查。执行官方案例、构建扩展和运行上游测试均以对应阶段的实测为准。

## 构建与环境清单

- [CMakeLists.txt](https://github.com/loco-3d/crocoddyl/blob/1f691f05361e3778a51bf0a2237ce011299a5e01/CMakeLists.txt)
- [benchmark/CMakeLists.txt](https://github.com/loco-3d/crocoddyl/blob/1f691f05361e3778a51bf0a2237ce011299a5e01/benchmark/CMakeLists.txt)
- [bindings/CMakeLists.txt](https://github.com/loco-3d/crocoddyl/blob/1f691f05361e3778a51bf0a2237ce011299a5e01/bindings/CMakeLists.txt)
- [bindings/python/crocoddyl/CMakeLists.txt](https://github.com/loco-3d/crocoddyl/blob/1f691f05361e3778a51bf0a2237ce011299a5e01/bindings/python/crocoddyl/CMakeLists.txt)
- [doc/reports/fddp/Makefile](https://github.com/loco-3d/crocoddyl/blob/1f691f05361e3778a51bf0a2237ce011299a5e01/doc/reports/fddp/Makefile)
- [examples/CMakeLists.txt](https://github.com/loco-3d/crocoddyl/blob/1f691f05361e3778a51bf0a2237ce011299a5e01/examples/CMakeLists.txt)
- [notebooks/CMakeLists.txt](https://github.com/loco-3d/crocoddyl/blob/1f691f05361e3778a51bf0a2237ce011299a5e01/notebooks/CMakeLists.txt)
- [package.xml](https://github.com/loco-3d/crocoddyl/blob/1f691f05361e3778a51bf0a2237ce011299a5e01/package.xml)
- [pyproject.toml](https://github.com/loco-3d/crocoddyl/blob/1f691f05361e3778a51bf0a2237ce011299a5e01/pyproject.toml)
- [unittest/CMakeLists.txt](https://github.com/loco-3d/crocoddyl/blob/1f691f05361e3778a51bf0a2237ce011299a5e01/unittest/CMakeLists.txt)
- [unittest/bindings/CMakeLists.txt](https://github.com/loco-3d/crocoddyl/blob/1f691f05361e3778a51bf0a2237ce011299a5e01/unittest/bindings/CMakeLists.txt)

## 上游样例候选

- [examples/__init__.py](https://github.com/loco-3d/crocoddyl/blob/1f691f05361e3778a51bf0a2237ce011299a5e01/examples/__init__.py)
- [examples/control/__init__.py](https://github.com/loco-3d/crocoddyl/blob/1f691f05361e3778a51bf0a2237ce011299a5e01/examples/control/__init__.py)
- [examples/control/aerial_manipulator_fwddyn.py](https://github.com/loco-3d/crocoddyl/blob/1f691f05361e3778a51bf0a2237ce011299a5e01/examples/control/aerial_manipulator_fwddyn.py)
- [examples/control/aerial_manipulator_invdyn.py](https://github.com/loco-3d/crocoddyl/blob/1f691f05361e3778a51bf0a2237ce011299a5e01/examples/control/aerial_manipulator_invdyn.py)
- [examples/control/b1_leg_6d_fwddyn.py](https://github.com/loco-3d/crocoddyl/blob/1f691f05361e3778a51bf0a2237ce011299a5e01/examples/control/b1_leg_6d_fwddyn.py)
- [examples/control/b1_leg_6d_invdyn.py](https://github.com/loco-3d/crocoddyl/blob/1f691f05361e3778a51bf0a2237ce011299a5e01/examples/control/b1_leg_6d_invdyn.py)
- [examples/control/biped_gaits_fwddyn.py](https://github.com/loco-3d/crocoddyl/blob/1f691f05361e3778a51bf0a2237ce011299a5e01/examples/control/biped_gaits_fwddyn.py)
- [examples/control/biped_gaits_invdyn.py](https://github.com/loco-3d/crocoddyl/blob/1f691f05361e3778a51bf0a2237ce011299a5e01/examples/control/biped_gaits_invdyn.py)
- [examples/control/biped_pose_fwddyn.py](https://github.com/loco-3d/crocoddyl/blob/1f691f05361e3778a51bf0a2237ce011299a5e01/examples/control/biped_pose_fwddyn.py)
- [examples/control/biped_pose_invdyn.py](https://github.com/loco-3d/crocoddyl/blob/1f691f05361e3778a51bf0a2237ce011299a5e01/examples/control/biped_pose_invdyn.py)
- [examples/control/biped_walk_ubound.py](https://github.com/loco-3d/crocoddyl/blob/1f691f05361e3778a51bf0a2237ce011299a5e01/examples/control/biped_walk_ubound.py)
- [examples/control/boxfddp_vs_boxddp.py](https://github.com/loco-3d/crocoddyl/blob/1f691f05361e3778a51bf0a2237ce011299a5e01/examples/control/boxfddp_vs_boxddp.py)

## 上游测试候选

当前检出范围内未发现。
