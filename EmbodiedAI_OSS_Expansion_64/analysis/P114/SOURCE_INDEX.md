# P114 stack-of-tasks/pinocchio 上游源码入口

固定提交 `80621ed3260e4c3d86b33bd366139c547a7b9fd1`，本次读取了 160 个实际检出文件。
Python 解析通过 57 个，失败 0 个。使用 Python 3.12.13。
本节是静态检查。执行官方案例、构建扩展和运行上游测试均以对应阶段的实测为准。

## 构建与环境清单

- [CMakeLists.txt](https://github.com/stack-of-tasks/pinocchio/blob/80621ed3260e4c3d86b33bd366139c547a7b9fd1/CMakeLists.txt)
- [benchmark/CMakeLists.txt](https://github.com/stack-of-tasks/pinocchio/blob/80621ed3260e4c3d86b33bd366139c547a7b9fd1/benchmark/CMakeLists.txt)
- [bindings/CMakeLists.txt](https://github.com/stack-of-tasks/pinocchio/blob/80621ed3260e4c3d86b33bd366139c547a7b9fd1/bindings/CMakeLists.txt)
- [bindings/python/CMakeLists.txt](https://github.com/stack-of-tasks/pinocchio/blob/80621ed3260e4c3d86b33bd366139c547a7b9fd1/bindings/python/CMakeLists.txt)
- [examples/CMakeLists.txt](https://github.com/stack-of-tasks/pinocchio/blob/80621ed3260e4c3d86b33bd366139c547a7b9fd1/examples/CMakeLists.txt)
- [examples/casadi/CMakeLists.txt](https://github.com/stack-of-tasks/pinocchio/blob/80621ed3260e4c3d86b33bd366139c547a7b9fd1/examples/casadi/CMakeLists.txt)
- [examples/codegen/CMakeLists.txt](https://github.com/stack-of-tasks/pinocchio/blob/80621ed3260e4c3d86b33bd366139c547a7b9fd1/examples/codegen/CMakeLists.txt)
- [examples/cppad/CMakeLists.txt](https://github.com/stack-of-tasks/pinocchio/blob/80621ed3260e4c3d86b33bd366139c547a7b9fd1/examples/cppad/CMakeLists.txt)
- [package.xml](https://github.com/stack-of-tasks/pinocchio/blob/80621ed3260e4c3d86b33bd366139c547a7b9fd1/package.xml)
- [pyproject.toml](https://github.com/stack-of-tasks/pinocchio/blob/80621ed3260e4c3d86b33bd366139c547a7b9fd1/pyproject.toml)
- [src/CMakeLists.txt](https://github.com/stack-of-tasks/pinocchio/blob/80621ed3260e4c3d86b33bd366139c547a7b9fd1/src/CMakeLists.txt)
- [unittest/CMakeLists.txt](https://github.com/stack-of-tasks/pinocchio/blob/80621ed3260e4c3d86b33bd366139c547a7b9fd1/unittest/CMakeLists.txt)
- [unittest/algorithm/CMakeLists.txt](https://github.com/stack-of-tasks/pinocchio/blob/80621ed3260e4c3d86b33bd366139c547a7b9fd1/unittest/algorithm/CMakeLists.txt)
- [unittest/algorithm/utils/CMakeLists.txt](https://github.com/stack-of-tasks/pinocchio/blob/80621ed3260e4c3d86b33bd366139c547a7b9fd1/unittest/algorithm/utils/CMakeLists.txt)

## 上游样例候选

- [examples/admm-constraint-solver.py](https://github.com/stack-of-tasks/pinocchio/blob/80621ed3260e4c3d86b33bd366139c547a7b9fd1/examples/admm-constraint-solver.py)
- [examples/anymal-simulation.py](https://github.com/stack-of-tasks/pinocchio/blob/80621ed3260e4c3d86b33bd366139c547a7b9fd1/examples/anymal-simulation.py)
- [examples/append-urdf-model-with-another-model.py](https://github.com/stack-of-tasks/pinocchio/blob/80621ed3260e4c3d86b33bd366139c547a7b9fd1/examples/append-urdf-model-with-another-model.py)
- [examples/build-reduced-model.cpp](https://github.com/stack-of-tasks/pinocchio/blob/80621ed3260e4c3d86b33bd366139c547a7b9fd1/examples/build-reduced-model.cpp)
- [examples/build-reduced-model.py](https://github.com/stack-of-tasks/pinocchio/blob/80621ed3260e4c3d86b33bd366139c547a7b9fd1/examples/build-reduced-model.py)
- [examples/candlewick-viewer-solo.py](https://github.com/stack-of-tasks/pinocchio/blob/80621ed3260e4c3d86b33bd366139c547a7b9fd1/examples/candlewick-viewer-solo.py)
- [examples/capsule-approximation.py](https://github.com/stack-of-tasks/pinocchio/blob/80621ed3260e4c3d86b33bd366139c547a7b9fd1/examples/capsule-approximation.py)
- [examples/casadi/cartpole.py](https://github.com/stack-of-tasks/pinocchio/blob/80621ed3260e4c3d86b33bd366139c547a7b9fd1/examples/casadi/cartpole.py)
- [examples/casadi/casadi-aba.cpp](https://github.com/stack-of-tasks/pinocchio/blob/80621ed3260e4c3d86b33bd366139c547a7b9fd1/examples/casadi/casadi-aba.cpp)
- [examples/casadi/casadi-crba.cpp](https://github.com/stack-of-tasks/pinocchio/blob/80621ed3260e4c3d86b33bd366139c547a7b9fd1/examples/casadi/casadi-crba.cpp)
- [examples/casadi/casadi-rnea.cpp](https://github.com/stack-of-tasks/pinocchio/blob/80621ed3260e4c3d86b33bd366139c547a7b9fd1/examples/casadi/casadi-rnea.cpp)
- [examples/casadi/quadrotor-ocp.py](https://github.com/stack-of-tasks/pinocchio/blob/80621ed3260e4c3d86b33bd366139c547a7b9fd1/examples/casadi/quadrotor-ocp.py)

## 上游测试候选

当前检出范围内未发现。
