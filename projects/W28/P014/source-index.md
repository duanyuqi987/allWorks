# P014 上游源码索引

课程周次 W28。真实提交为 41be219fe4ecc43bf0e0c2b42a523f8755ccc0bd，Git 树有 1343 条文件或子模块记录。

[固定提交](https://github.com/HKUST-Aerial-Robotics/Fast-Planner/tree/41be219fe4ecc43bf0e0c2b42a523f8755ccc0bd) · [课程阅读要求](../../../inputs/EmbodiedAI_95_Labs_48Weeks/weeks/W28/P014_fast-planner/SOURCE_MAP.md)

以下入口来自该提交的文件树。调用链、可运行用例与测试结果见各项目验收记录。

## 课程提及路径

- [fast_planner/plan_env/CMakeLists.txt](https://github.com/HKUST-Aerial-Robotics/Fast-Planner/blob/41be219fe4ecc43bf0e0c2b42a523f8755ccc0bd/fast_planner/plan_env/CMakeLists.txt)
- [fast_planner/plan_env/package.xml](https://github.com/HKUST-Aerial-Robotics/Fast-Planner/blob/41be219fe4ecc43bf0e0c2b42a523f8755ccc0bd/fast_planner/plan_env/package.xml)
- [fast_planner/plan_env/src/edt_environment.cpp](https://github.com/HKUST-Aerial-Robotics/Fast-Planner/blob/41be219fe4ecc43bf0e0c2b42a523f8755ccc0bd/fast_planner/plan_env/src/edt_environment.cpp)
- [fast_planner/plan_env/src/obj_generator.cpp](https://github.com/HKUST-Aerial-Robotics/Fast-Planner/blob/41be219fe4ecc43bf0e0c2b42a523f8755ccc0bd/fast_planner/plan_env/src/obj_generator.cpp)
- [fast_planner/plan_env/src/obj_predictor.cpp](https://github.com/HKUST-Aerial-Robotics/Fast-Planner/blob/41be219fe4ecc43bf0e0c2b42a523f8755ccc0bd/fast_planner/plan_env/src/obj_predictor.cpp)
- [fast_planner/plan_env/src/raycast.cpp](https://github.com/HKUST-Aerial-Robotics/Fast-Planner/blob/41be219fe4ecc43bf0e0c2b42a523f8755ccc0bd/fast_planner/plan_env/src/raycast.cpp)
- [fast_planner/plan_env/src/sdf_map.cpp](https://github.com/HKUST-Aerial-Robotics/Fast-Planner/blob/41be219fe4ecc43bf0e0c2b42a523f8755ccc0bd/fast_planner/plan_env/src/sdf_map.cpp)
- [fast_planner/plan_env/include/plan_env/edt_environment.h](https://github.com/HKUST-Aerial-Robotics/Fast-Planner/blob/41be219fe4ecc43bf0e0c2b42a523f8755ccc0bd/fast_planner/plan_env/include/plan_env/edt_environment.h)
- [fast_planner/plan_env/include/plan_env/linear_obj_model.hpp](https://github.com/HKUST-Aerial-Robotics/Fast-Planner/blob/41be219fe4ecc43bf0e0c2b42a523f8755ccc0bd/fast_planner/plan_env/include/plan_env/linear_obj_model.hpp)
- [fast_planner/plan_env/include/plan_env/obj_predictor.h](https://github.com/HKUST-Aerial-Robotics/Fast-Planner/blob/41be219fe4ecc43bf0e0c2b42a523f8755ccc0bd/fast_planner/plan_env/include/plan_env/obj_predictor.h)
- [fast_planner/plan_env/include/plan_env/polynomial_traj.hpp](https://github.com/HKUST-Aerial-Robotics/Fast-Planner/blob/41be219fe4ecc43bf0e0c2b42a523f8755ccc0bd/fast_planner/plan_env/include/plan_env/polynomial_traj.hpp)
- [fast_planner/plan_env/include/plan_env/raycast.h](https://github.com/HKUST-Aerial-Robotics/Fast-Planner/blob/41be219fe4ecc43bf0e0c2b42a523f8755ccc0bd/fast_planner/plan_env/include/plan_env/raycast.h)

本类识别 13 条。

## 依赖与许可证

- [LICENSE](https://github.com/HKUST-Aerial-Robotics/Fast-Planner/blob/41be219fe4ecc43bf0e0c2b42a523f8755ccc0bd/LICENSE)
- [README.md](https://github.com/HKUST-Aerial-Robotics/Fast-Planner/blob/41be219fe4ecc43bf0e0c2b42a523f8755ccc0bd/README.md)

本类识别 2 条。

## 官方示例线索

- [uav_simulator/so3_quadrotor_simulator/include/ode/libs/numeric/odeint/examples/bind_member_functions.cpp](https://github.com/HKUST-Aerial-Robotics/Fast-Planner/blob/41be219fe4ecc43bf0e0c2b42a523f8755ccc0bd/uav_simulator/so3_quadrotor_simulator/include/ode/libs/numeric/odeint/examples/bind_member_functions.cpp)
- [uav_simulator/so3_quadrotor_simulator/include/ode/libs/numeric/odeint/examples/bind_member_functions_cpp11.cpp](https://github.com/HKUST-Aerial-Robotics/Fast-Planner/blob/41be219fe4ecc43bf0e0c2b42a523f8755ccc0bd/uav_simulator/so3_quadrotor_simulator/include/ode/libs/numeric/odeint/examples/bind_member_functions_cpp11.cpp)
- [uav_simulator/so3_quadrotor_simulator/include/ode/libs/numeric/odeint/examples/bulirsch_stoer.cpp](https://github.com/HKUST-Aerial-Robotics/Fast-Planner/blob/41be219fe4ecc43bf0e0c2b42a523f8755ccc0bd/uav_simulator/so3_quadrotor_simulator/include/ode/libs/numeric/odeint/examples/bulirsch_stoer.cpp)
- [uav_simulator/so3_quadrotor_simulator/include/ode/libs/numeric/odeint/examples/chaotic_system.cpp](https://github.com/HKUST-Aerial-Robotics/Fast-Planner/blob/41be219fe4ecc43bf0e0c2b42a523f8755ccc0bd/uav_simulator/so3_quadrotor_simulator/include/ode/libs/numeric/odeint/examples/chaotic_system.cpp)
- [uav_simulator/so3_quadrotor_simulator/include/ode/libs/numeric/odeint/examples/elliptic.py](https://github.com/HKUST-Aerial-Robotics/Fast-Planner/blob/41be219fe4ecc43bf0e0c2b42a523f8755ccc0bd/uav_simulator/so3_quadrotor_simulator/include/ode/libs/numeric/odeint/examples/elliptic.py)
- [uav_simulator/so3_quadrotor_simulator/include/ode/libs/numeric/odeint/examples/elliptic_functions.cpp](https://github.com/HKUST-Aerial-Robotics/Fast-Planner/blob/41be219fe4ecc43bf0e0c2b42a523f8755ccc0bd/uav_simulator/so3_quadrotor_simulator/include/ode/libs/numeric/odeint/examples/elliptic_functions.cpp)
- [uav_simulator/so3_quadrotor_simulator/include/ode/libs/numeric/odeint/examples/fpu.cpp](https://github.com/HKUST-Aerial-Robotics/Fast-Planner/blob/41be219fe4ecc43bf0e0c2b42a523f8755ccc0bd/uav_simulator/so3_quadrotor_simulator/include/ode/libs/numeric/odeint/examples/fpu.cpp)
- [uav_simulator/so3_quadrotor_simulator/include/ode/libs/numeric/odeint/examples/generation_functions.cpp](https://github.com/HKUST-Aerial-Robotics/Fast-Planner/blob/41be219fe4ecc43bf0e0c2b42a523f8755ccc0bd/uav_simulator/so3_quadrotor_simulator/include/ode/libs/numeric/odeint/examples/generation_functions.cpp)
- [uav_simulator/so3_quadrotor_simulator/include/ode/libs/numeric/odeint/examples/gram_schmidt.hpp](https://github.com/HKUST-Aerial-Robotics/Fast-Planner/blob/41be219fe4ecc43bf0e0c2b42a523f8755ccc0bd/uav_simulator/so3_quadrotor_simulator/include/ode/libs/numeric/odeint/examples/gram_schmidt.hpp)
- [uav_simulator/so3_quadrotor_simulator/include/ode/libs/numeric/odeint/examples/harmonic_oscillator.cpp](https://github.com/HKUST-Aerial-Robotics/Fast-Planner/blob/41be219fe4ecc43bf0e0c2b42a523f8755ccc0bd/uav_simulator/so3_quadrotor_simulator/include/ode/libs/numeric/odeint/examples/harmonic_oscillator.cpp)
- [uav_simulator/so3_quadrotor_simulator/include/ode/libs/numeric/odeint/examples/harmonic_oscillator_units.cpp](https://github.com/HKUST-Aerial-Robotics/Fast-Planner/blob/41be219fe4ecc43bf0e0c2b42a523f8755ccc0bd/uav_simulator/so3_quadrotor_simulator/include/ode/libs/numeric/odeint/examples/harmonic_oscillator_units.cpp)
- [uav_simulator/so3_quadrotor_simulator/include/ode/libs/numeric/odeint/examples/heun.cpp](https://github.com/HKUST-Aerial-Robotics/Fast-Planner/blob/41be219fe4ecc43bf0e0c2b42a523f8755ccc0bd/uav_simulator/so3_quadrotor_simulator/include/ode/libs/numeric/odeint/examples/heun.cpp)

本类识别 40 条。

## 测试与持续集成线索

- [uav_simulator/so3_quadrotor_simulator/include/ode/libs/numeric/odeint/test/adams_bashforth.cpp](https://github.com/HKUST-Aerial-Robotics/Fast-Planner/blob/41be219fe4ecc43bf0e0c2b42a523f8755ccc0bd/uav_simulator/so3_quadrotor_simulator/include/ode/libs/numeric/odeint/test/adams_bashforth.cpp)
- [uav_simulator/so3_quadrotor_simulator/include/ode/libs/numeric/odeint/test/adams_bashforth_moulton.cpp](https://github.com/HKUST-Aerial-Robotics/Fast-Planner/blob/41be219fe4ecc43bf0e0c2b42a523f8755ccc0bd/uav_simulator/so3_quadrotor_simulator/include/ode/libs/numeric/odeint/test/adams_bashforth_moulton.cpp)
- [uav_simulator/so3_quadrotor_simulator/include/ode/libs/numeric/odeint/test/adams_moulton.cpp](https://github.com/HKUST-Aerial-Robotics/Fast-Planner/blob/41be219fe4ecc43bf0e0c2b42a523f8755ccc0bd/uav_simulator/so3_quadrotor_simulator/include/ode/libs/numeric/odeint/test/adams_moulton.cpp)
- [uav_simulator/so3_quadrotor_simulator/include/ode/libs/numeric/odeint/test/boost_units_helpers.hpp](https://github.com/HKUST-Aerial-Robotics/Fast-Planner/blob/41be219fe4ecc43bf0e0c2b42a523f8755ccc0bd/uav_simulator/so3_quadrotor_simulator/include/ode/libs/numeric/odeint/test/boost_units_helpers.hpp)
- [uav_simulator/so3_quadrotor_simulator/include/ode/libs/numeric/odeint/test/bulirsch_stoer.cpp](https://github.com/HKUST-Aerial-Robotics/Fast-Planner/blob/41be219fe4ecc43bf0e0c2b42a523f8755ccc0bd/uav_simulator/so3_quadrotor_simulator/include/ode/libs/numeric/odeint/test/bulirsch_stoer.cpp)
- [uav_simulator/so3_quadrotor_simulator/include/ode/libs/numeric/odeint/test/const_range.hpp](https://github.com/HKUST-Aerial-Robotics/Fast-Planner/blob/41be219fe4ecc43bf0e0c2b42a523f8755ccc0bd/uav_simulator/so3_quadrotor_simulator/include/ode/libs/numeric/odeint/test/const_range.hpp)
- [uav_simulator/so3_quadrotor_simulator/include/ode/libs/numeric/odeint/test/default_operations.cpp](https://github.com/HKUST-Aerial-Robotics/Fast-Planner/blob/41be219fe4ecc43bf0e0c2b42a523f8755ccc0bd/uav_simulator/so3_quadrotor_simulator/include/ode/libs/numeric/odeint/test/default_operations.cpp)
- [uav_simulator/so3_quadrotor_simulator/include/ode/libs/numeric/odeint/test/diagnostic_state_type.hpp](https://github.com/HKUST-Aerial-Robotics/Fast-Planner/blob/41be219fe4ecc43bf0e0c2b42a523f8755ccc0bd/uav_simulator/so3_quadrotor_simulator/include/ode/libs/numeric/odeint/test/diagnostic_state_type.hpp)
- [uav_simulator/so3_quadrotor_simulator/include/ode/libs/numeric/odeint/test/dummy_odes.hpp](https://github.com/HKUST-Aerial-Robotics/Fast-Planner/blob/41be219fe4ecc43bf0e0c2b42a523f8755ccc0bd/uav_simulator/so3_quadrotor_simulator/include/ode/libs/numeric/odeint/test/dummy_odes.hpp)
- [uav_simulator/so3_quadrotor_simulator/include/ode/libs/numeric/odeint/test/dummy_steppers.hpp](https://github.com/HKUST-Aerial-Robotics/Fast-Planner/blob/41be219fe4ecc43bf0e0c2b42a523f8755ccc0bd/uav_simulator/so3_quadrotor_simulator/include/ode/libs/numeric/odeint/test/dummy_steppers.hpp)
- [uav_simulator/so3_quadrotor_simulator/include/ode/libs/numeric/odeint/test/euler_stepper.cpp](https://github.com/HKUST-Aerial-Robotics/Fast-Planner/blob/41be219fe4ecc43bf0e0c2b42a523f8755ccc0bd/uav_simulator/so3_quadrotor_simulator/include/ode/libs/numeric/odeint/test/euler_stepper.cpp)
- [uav_simulator/so3_quadrotor_simulator/include/ode/libs/numeric/odeint/test/fusion_algebra.cpp](https://github.com/HKUST-Aerial-Robotics/Fast-Planner/blob/41be219fe4ecc43bf0e0c2b42a523f8755ccc0bd/uav_simulator/so3_quadrotor_simulator/include/ode/libs/numeric/odeint/test/fusion_algebra.cpp)

本类识别 39 条。
