# P112 erwincoumans/motion_imitation 上游源码入口

固定提交 `d0e7b963c5a301984352d25a3ee0820266fa4218`，本次读取了 121 个实际检出文件。
Python 解析通过 90 个，失败 0 个。使用 Python 3.12.13。
本节是静态检查。执行官方案例、构建扩展和运行上游测试均以对应阶段的实测为准。

## 构建与环境清单

- [requirements.txt](https://github.com/erwincoumans/motion_imitation/blob/d0e7b963c5a301984352d25a3ee0820266fa4218/requirements.txt)
- [setup.py](https://github.com/erwincoumans/motion_imitation/blob/d0e7b963c5a301984352d25a3ee0820266fa4218/setup.py)
- [third_party/eigen3/include/unsupported/CMakeLists.txt](https://github.com/erwincoumans/motion_imitation/blob/d0e7b963c5a301984352d25a3ee0820266fa4218/third_party/eigen3/include/unsupported/CMakeLists.txt)
- [third_party/eigen3/include/unsupported/Eigen/CMakeLists.txt](https://github.com/erwincoumans/motion_imitation/blob/d0e7b963c5a301984352d25a3ee0820266fa4218/third_party/eigen3/include/unsupported/Eigen/CMakeLists.txt)
- [third_party/eigen3/include/unsupported/Eigen/CXX11/CMakeLists.txt](https://github.com/erwincoumans/motion_imitation/blob/d0e7b963c5a301984352d25a3ee0820266fa4218/third_party/eigen3/include/unsupported/Eigen/CXX11/CMakeLists.txt)
- [third_party/eigen3/include/unsupported/Eigen/src/EulerAngles/CMakeLists.txt](https://github.com/erwincoumans/motion_imitation/blob/d0e7b963c5a301984352d25a3ee0820266fa4218/third_party/eigen3/include/unsupported/Eigen/src/EulerAngles/CMakeLists.txt)
- [third_party/eigen3/include/unsupported/doc/CMakeLists.txt](https://github.com/erwincoumans/motion_imitation/blob/d0e7b963c5a301984352d25a3ee0820266fa4218/third_party/eigen3/include/unsupported/doc/CMakeLists.txt)
- [third_party/eigen3/include/unsupported/doc/examples/CMakeLists.txt](https://github.com/erwincoumans/motion_imitation/blob/d0e7b963c5a301984352d25a3ee0820266fa4218/third_party/eigen3/include/unsupported/doc/examples/CMakeLists.txt)
- [third_party/eigen3/include/unsupported/doc/examples/SYCL/CMakeLists.txt](https://github.com/erwincoumans/motion_imitation/blob/d0e7b963c5a301984352d25a3ee0820266fa4218/third_party/eigen3/include/unsupported/doc/examples/SYCL/CMakeLists.txt)
- [third_party/eigen3/include/unsupported/doc/snippets/CMakeLists.txt](https://github.com/erwincoumans/motion_imitation/blob/d0e7b963c5a301984352d25a3ee0820266fa4218/third_party/eigen3/include/unsupported/doc/snippets/CMakeLists.txt)
- [third_party/eigen3/include/unsupported/test/CMakeLists.txt](https://github.com/erwincoumans/motion_imitation/blob/d0e7b963c5a301984352d25a3ee0820266fa4218/third_party/eigen3/include/unsupported/test/CMakeLists.txt)
- [third_party/qpoases/CMakeLists.txt](https://github.com/erwincoumans/motion_imitation/blob/d0e7b963c5a301984352d25a3ee0820266fa4218/third_party/qpoases/CMakeLists.txt)
- [third_party/qpoases/Makefile](https://github.com/erwincoumans/motion_imitation/blob/d0e7b963c5a301984352d25a3ee0820266fa4218/third_party/qpoases/Makefile)
- [third_party/qpoases/src/Makefile](https://github.com/erwincoumans/motion_imitation/blob/d0e7b963c5a301984352d25a3ee0820266fa4218/third_party/qpoases/src/Makefile)

## 上游样例候选

- [motion_imitation/examples/__init__.py](https://github.com/erwincoumans/motion_imitation/blob/d0e7b963c5a301984352d25a3ee0820266fa4218/motion_imitation/examples/__init__.py)
- [motion_imitation/examples/a1_robot_exercise.py](https://github.com/erwincoumans/motion_imitation/blob/d0e7b963c5a301984352d25a3ee0820266fa4218/motion_imitation/examples/a1_robot_exercise.py)
- [motion_imitation/examples/a1_robot_sim_to_real.py](https://github.com/erwincoumans/motion_imitation/blob/d0e7b963c5a301984352d25a3ee0820266fa4218/motion_imitation/examples/a1_robot_sim_to_real.py)
- [motion_imitation/examples/example.py](https://github.com/erwincoumans/motion_imitation/blob/d0e7b963c5a301984352d25a3ee0820266fa4218/motion_imitation/examples/example.py)
- [motion_imitation/examples/mpc_example.py](https://github.com/erwincoumans/motion_imitation/blob/d0e7b963c5a301984352d25a3ee0820266fa4218/motion_imitation/examples/mpc_example.py)
- [motion_imitation/examples/random_action.py](https://github.com/erwincoumans/motion_imitation/blob/d0e7b963c5a301984352d25a3ee0820266fa4218/motion_imitation/examples/random_action.py)
- [motion_imitation/examples/replay_actions.py](https://github.com/erwincoumans/motion_imitation/blob/d0e7b963c5a301984352d25a3ee0820266fa4218/motion_imitation/examples/replay_actions.py)
- [motion_imitation/examples/test_env_gui.py](https://github.com/erwincoumans/motion_imitation/blob/d0e7b963c5a301984352d25a3ee0820266fa4218/motion_imitation/examples/test_env_gui.py)
- [motion_imitation/examples/test_robot_interface.py](https://github.com/erwincoumans/motion_imitation/blob/d0e7b963c5a301984352d25a3ee0820266fa4218/motion_imitation/examples/test_robot_interface.py)
- [motion_imitation/examples/whole_body_controller_example.py](https://github.com/erwincoumans/motion_imitation/blob/d0e7b963c5a301984352d25a3ee0820266fa4218/motion_imitation/examples/whole_body_controller_example.py)

## 上游测试候选

- [motion_imitation/examples/test_env_gui.py](https://github.com/erwincoumans/motion_imitation/blob/d0e7b963c5a301984352d25a3ee0820266fa4218/motion_imitation/examples/test_env_gui.py)
- [motion_imitation/examples/test_robot_interface.py](https://github.com/erwincoumans/motion_imitation/blob/d0e7b963c5a301984352d25a3ee0820266fa4218/motion_imitation/examples/test_robot_interface.py)

## 主要 Python 文件与入口符号

- [setup.py](https://github.com/erwincoumans/motion_imitation/blob/d0e7b963c5a301984352d25a3ee0820266fa4218/setup.py) · `parallelCCompile`
- [motion_imitation/run.py](https://github.com/erwincoumans/motion_imitation/blob/d0e7b963c5a301984352d25a3ee0820266fa4218/motion_imitation/run.py) · `set_rand_seed`、`build_model`、`train`、`test`、`main`
- [mpc_controller/a1_sim.py](https://github.com/erwincoumans/motion_imitation/blob/d0e7b963c5a301984352d25a3ee0820266fa4218/mpc_controller/a1_sim.py) · `A1MotorModel`、`SimpleRobot`
- [mpc_controller/com_velocity_estimator.py](https://github.com/erwincoumans/motion_imitation/blob/d0e7b963c5a301984352d25a3ee0820266fa4218/mpc_controller/com_velocity_estimator.py) · `MovingWindowFilter`、`COMVelocityEstimator`
- [mpc_controller/foot_stepper.py](https://github.com/erwincoumans/motion_imitation/blob/d0e7b963c5a301984352d25a3ee0820266fa4218/mpc_controller/foot_stepper.py) · `StepInput`、`StepOutput`、`FootStepper`
- [mpc_controller/gait_generator.py](https://github.com/erwincoumans/motion_imitation/blob/d0e7b963c5a301984352d25a3ee0820266fa4218/mpc_controller/gait_generator.py) · `LegState`、`GaitGenerator`
- [mpc_controller/laikago_sim.py](https://github.com/erwincoumans/motion_imitation/blob/d0e7b963c5a301984352d25a3ee0820266fa4218/mpc_controller/laikago_sim.py) · `LaikagoMotorModel`、`SimpleRobot`
- [mpc_controller/leg_controller.py](https://github.com/erwincoumans/motion_imitation/blob/d0e7b963c5a301984352d25a3ee0820266fa4218/mpc_controller/leg_controller.py) · `LegController`
- [mpc_controller/locomotion_controller.py](https://github.com/erwincoumans/motion_imitation/blob/d0e7b963c5a301984352d25a3ee0820266fa4218/mpc_controller/locomotion_controller.py) · `LocomotionController`
- [mpc_controller/locomotion_controller_example.py](https://github.com/erwincoumans/motion_imitation/blob/d0e7b963c5a301984352d25a3ee0820266fa4218/mpc_controller/locomotion_controller_example.py) · `_generate_example_linear_angular_speed`、`_setup_controller`、`_update_controller_params`、`_run_example`、`main`
- [mpc_controller/model_predictive_control.py](https://github.com/erwincoumans/motion_imitation/blob/d0e7b963c5a301984352d25a3ee0820266fa4218/mpc_controller/model_predictive_control.py) · `compute_contact_force_projection_matrix`、`plan_foot_contact_force`
- [mpc_controller/openloop_gait_generator.py](https://github.com/erwincoumans/motion_imitation/blob/d0e7b963c5a301984352d25a3ee0820266fa4218/mpc_controller/openloop_gait_generator.py) · `OpenloopGaitGenerator`
