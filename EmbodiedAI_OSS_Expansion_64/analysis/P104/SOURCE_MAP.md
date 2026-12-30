# P104 Drake 源码地图

源码定位提交 `778ac9e2147ae4b9053db8489196f9d38cd5d9ad`。以下文件使用 GitHub 固定提交链接。 `SDK` 指独立安装的 `v1.51.1` 发行 wheel。

| 入口 | 数据与职责 | 固定源码 |
| --- | --- | --- |
| `DefineExamplesPendulum` | 将摆杆系统和输入、参数、状态类型提供给 Python | [examples_py_pendulum.cc#L18](https://github.com/RobotLocomotion/drake/blob/778ac9e2147ae4b9053db8489196f9d38cd5d9ad/bindings/pydrake/examples/examples_py_pendulum.cc#L18) |
| `PendulumPlant::DoCalcTimeDerivatives` | 读取角度、角速度、质量、长度、阻尼与力矩，计算 `[θ̇, θ̈]` | [pendulum_plant.cc#L41](https://github.com/RobotLocomotion/drake/blob/778ac9e2147ae4b9053db8489196f9d38cd5d9ad/examples/pendulum/pendulum_plant.cc#L41) |
| `AcrobotPlant::MassMatrix` | 两旋转关节的构型通过 `M(q)` 和动力学偏差耦合，执行输入作用在肘轴 | [acrobot_plant.cc#L55](https://github.com/RobotLocomotion/drake/blob/778ac9e2147ae4b9053db8489196f9d38cd5d9ad/examples/acrobot/acrobot_plant.cc#L55) |
| `Simulator::AdvanceTo` | 初始化后推进上下文时间，交给积分器与事件处理流程 | [simulator.cc#L302](https://github.com/RobotLocomotion/drake/blob/778ac9e2147ae4b9053db8489196f9d38cd5d9ad/systems/analysis/simulator.cc#L302) |
| `DirectCollocationConstraint::DoEval` | 根据两端状态和导数构造配点状态，对中点动力学形成相等约束 | [direct_collocation.cc#L188](https://github.com/RobotLocomotion/drake/blob/778ac9e2147ae4b9053db8489196f9d38cd5d9ad/planning/trajectory_optimization/direct_collocation.cc#L188) |
| `OsqpSolver::DoSolve2` | 将二次规划输入映射到 OSQP 并处理返回状态和解 | [osqp_solver.cc#L275](https://github.com/RobotLocomotion/drake/blob/778ac9e2147ae4b9053db8489196f9d38cd5d9ad/solvers/osqp_solver.cc#L275) |
| `TestPendulum` | 核对输入和状态绑定、参数、几何注册、轨迹随时间更新 | [pendulum_test.py#L16](https://github.com/RobotLocomotion/drake/blob/778ac9e2147ae4b9053db8489196f9d38cd5d9ad/bindings/pydrake/examples/test/pendulum_test.py#L16) |

典型调用链是 `PendulumPlant` → `CreateDefaultContext` 与端口 `FixValue` → `Simulator.AdvanceTo` → `DoCalcTimeDerivatives` → 从同一上下文读取状态。Python `v1.51.1` 的摆杆专用参数接口绑定的是双精度类型，自动微分案例先写双精度参数，再做系统标量转换，使用通用上下文写入带种子的状态和输入。 [发行版绑定实现](https://github.com/RobotLocomotion/drake/blob/v1.51.1/bindings/pydrake/examples/examples_py_pendulum.cc#L22) · [自动微分 API](https://drake.mit.edu/pydrake/pydrake.autodiffutils.html)
