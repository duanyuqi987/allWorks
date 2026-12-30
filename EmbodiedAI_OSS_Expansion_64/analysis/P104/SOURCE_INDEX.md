# P104 RobotLocomotion/drake 上游源码入口

固定提交 `778ac9e2147ae4b9053db8489196f9d38cd5d9ad`，本次读取了 160 个实际检出文件。
Python 解析通过 18 个，失败 0 个。使用 Python 3.12.13。
本节是静态检查。执行官方案例、构建扩展和运行上游测试均以对应阶段的实测为准。

## 构建与环境清单

当前检出范围内未发现。

## 上游样例候选

- [bindings/pydrake/examples/examples_py.cc](https://github.com/RobotLocomotion/drake/blob/778ac9e2147ae4b9053db8489196f9d38cd5d9ad/bindings/pydrake/examples/examples_py.cc)
- [bindings/pydrake/examples/examples_py_acrobot.cc](https://github.com/RobotLocomotion/drake/blob/778ac9e2147ae4b9053db8489196f9d38cd5d9ad/bindings/pydrake/examples/examples_py_acrobot.cc)
- [bindings/pydrake/examples/examples_py_compass_gait.cc](https://github.com/RobotLocomotion/drake/blob/778ac9e2147ae4b9053db8489196f9d38cd5d9ad/bindings/pydrake/examples/examples_py_compass_gait.cc)
- [bindings/pydrake/examples/examples_py_pendulum.cc](https://github.com/RobotLocomotion/drake/blob/778ac9e2147ae4b9053db8489196f9d38cd5d9ad/bindings/pydrake/examples/examples_py_pendulum.cc)
- [bindings/pydrake/examples/examples_py_quadrotor.cc](https://github.com/RobotLocomotion/drake/blob/778ac9e2147ae4b9053db8489196f9d38cd5d9ad/bindings/pydrake/examples/examples_py_quadrotor.cc)
- [bindings/pydrake/examples/examples_py_rimless_wheel.cc](https://github.com/RobotLocomotion/drake/blob/778ac9e2147ae4b9053db8489196f9d38cd5d9ad/bindings/pydrake/examples/examples_py_rimless_wheel.cc)
- [bindings/pydrake/examples/examples_py_van_der_pol.cc](https://github.com/RobotLocomotion/drake/blob/778ac9e2147ae4b9053db8489196f9d38cd5d9ad/bindings/pydrake/examples/examples_py_van_der_pol.cc)
- [bindings/pydrake/examples/gym/__init__.py](https://github.com/RobotLocomotion/drake/blob/778ac9e2147ae4b9053db8489196f9d38cd5d9ad/bindings/pydrake/examples/gym/__init__.py)
- [bindings/pydrake/examples/gym/_bazel_cwd_helpers.py](https://github.com/RobotLocomotion/drake/blob/778ac9e2147ae4b9053db8489196f9d38cd5d9ad/bindings/pydrake/examples/gym/_bazel_cwd_helpers.py)
- [bindings/pydrake/examples/gym/envs/cart_pole.py](https://github.com/RobotLocomotion/drake/blob/778ac9e2147ae4b9053db8489196f9d38cd5d9ad/bindings/pydrake/examples/gym/envs/cart_pole.py)
- [bindings/pydrake/examples/gym/models/cartpole_BSA.sdf](https://github.com/RobotLocomotion/drake/blob/778ac9e2147ae4b9053db8489196f9d38cd5d9ad/bindings/pydrake/examples/gym/models/cartpole_BSA.sdf)
- [bindings/pydrake/examples/gym/named_view_helpers.py](https://github.com/RobotLocomotion/drake/blob/778ac9e2147ae4b9053db8489196f9d38cd5d9ad/bindings/pydrake/examples/gym/named_view_helpers.py)

## 上游测试候选

- [bindings/pydrake/examples/test/acrobot_test.py](https://github.com/RobotLocomotion/drake/blob/778ac9e2147ae4b9053db8489196f9d38cd5d9ad/bindings/pydrake/examples/test/acrobot_test.py)
- [bindings/pydrake/examples/test/compass_gait_test.py](https://github.com/RobotLocomotion/drake/blob/778ac9e2147ae4b9053db8489196f9d38cd5d9ad/bindings/pydrake/examples/test/compass_gait_test.py)
- [bindings/pydrake/examples/test/pendulum_test.py](https://github.com/RobotLocomotion/drake/blob/778ac9e2147ae4b9053db8489196f9d38cd5d9ad/bindings/pydrake/examples/test/pendulum_test.py)
- [bindings/pydrake/examples/test/quadrotor_test.py](https://github.com/RobotLocomotion/drake/blob/778ac9e2147ae4b9053db8489196f9d38cd5d9ad/bindings/pydrake/examples/test/quadrotor_test.py)
- [bindings/pydrake/examples/test/rimless_wheel_test.py](https://github.com/RobotLocomotion/drake/blob/778ac9e2147ae4b9053db8489196f9d38cd5d9ad/bindings/pydrake/examples/test/rimless_wheel_test.py)
- [bindings/pydrake/examples/test/van_der_pol_test.py](https://github.com/RobotLocomotion/drake/blob/778ac9e2147ae4b9053db8489196f9d38cd5d9ad/bindings/pydrake/examples/test/van_der_pol_test.py)
- [examples/pendulum/test/pendulum_geometry_test.cc](https://github.com/RobotLocomotion/drake/blob/778ac9e2147ae4b9053db8489196f9d38cd5d9ad/examples/pendulum/test/pendulum_geometry_test.cc)
- [examples/pendulum/test/pendulum_plant_test.cc](https://github.com/RobotLocomotion/drake/blob/778ac9e2147ae4b9053db8489196f9d38cd5d9ad/examples/pendulum/test/pendulum_plant_test.cc)
- [examples/pendulum/test/urdf_dynamics_test.cc](https://github.com/RobotLocomotion/drake/blob/778ac9e2147ae4b9053db8489196f9d38cd5d9ad/examples/pendulum/test/urdf_dynamics_test.cc)
- [systems/analysis/test/antiderivative_function_test.cc](https://github.com/RobotLocomotion/drake/blob/778ac9e2147ae4b9053db8489196f9d38cd5d9ad/systems/analysis/test/antiderivative_function_test.cc)
- [systems/analysis/test/batch_eval_test.cc](https://github.com/RobotLocomotion/drake/blob/778ac9e2147ae4b9053db8489196f9d38cd5d9ad/systems/analysis/test/batch_eval_test.cc)
- [systems/analysis/test/bogacki_shampine3_integrator_test.cc](https://github.com/RobotLocomotion/drake/blob/778ac9e2147ae4b9053db8489196f9d38cd5d9ad/systems/analysis/test/bogacki_shampine3_integrator_test.cc)

## 主要 Python 文件与入口符号

- [bindings/pydrake/systems/planar_scenegraph_visualizer.py](https://github.com/RobotLocomotion/drake/blob/778ac9e2147ae4b9053db8489196f9d38cd5d9ad/bindings/pydrake/systems/planar_scenegraph_visualizer.py) · `PlanarSceneGraphVisualizer`、`ConnectPlanarSceneGraphVisualizer`
