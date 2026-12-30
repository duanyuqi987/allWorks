"""在无显示的 CPU 环境对照 Drake 摆杆、求导和约束求解。"""

import json
import math
from importlib.metadata import version

import numpy as np
from pydrake.autodiffutils import ExtractGradient, InitializeAutoDiff
from pydrake.examples import PendulumPlant
from pydrake.solvers import MathematicalProgram, OsqpSolver
from pydrake.systems.analysis import Simulator

from demo import Pendulum, simulate


def set_parameters(plant, context, model):
    """将教学模型的质量、杆长、重力和阻尼写入 Drake 上下文。"""
    params = plant.get_mutable_parameters(context)
    params.set_mass(model.mass_kg)
    params.set_length(model.length_m)
    params.set_gravity(model.gravity_mps2)
    params.set_damping(model.damping_nm_per_radps)


def simulate_drake(model: Pendulum, initial: tuple[float, float], duration_s: float) -> tuple[float, float]:
    """运行 Drake 自适应步长积分，返回指定时刻的角度和角速度。"""
    plant = PendulumPlant()
    simulator = Simulator(plant)
    simulator.get_mutable_integrator().set_target_accuracy(1e-9)
    context = simulator.get_mutable_context()
    set_parameters(plant, context, model)
    context.SetContinuousState(initial)
    plant.get_input_port().FixValue(context, [0.0])
    simulator.AdvanceTo(duration_s)
    angle, speed = simulator.get_context().get_continuous_state_vector().CopyToVector()
    return float(angle), float(speed)


def check_autodiff(model: Pendulum, angle_rad: float) -> list[float]:
    """比较 Drake 的角加速度梯度与解析解，输入顺序为角度、角速度和力矩。"""
    double_plant = PendulumPlant()
    double_context = double_plant.CreateDefaultContext()
    set_parameters(double_plant, double_context, model)
    plant = double_plant.ToAutoDiffXd()
    context = plant.CreateDefaultContext()
    context.SetTimeStateAndParametersFrom(double_context)
    theta, speed, torque = InitializeAutoDiff(np.array([angle_rad, 0.0, 0.0])).reshape(-1)
    context.SetContinuousState(np.array([theta, speed]))
    plant.get_input_port().FixValue(context, np.array([torque]))
    acceleration = plant.EvalTimeDerivatives(context).CopyToVector()[1]
    gradient = ExtractGradient(np.array([acceleration]))[0]
    inertia = model.mass_kg * model.length_m**2
    expected = [-model.gravity_mps2 * math.cos(angle_rad) / model.length_m,
                -model.damping_nm_per_radps / inertia, 1.0 / inertia]
    np.testing.assert_allclose(gradient, expected, rtol=0, atol=1e-12)
    return gradient.tolist()


def check_torque_bound() -> float:
    """最小化扭矩跟踪代价，并检查解位于 0.2 N·m 的饱和边界。"""
    program = MathematicalProgram()
    torque = program.NewContinuousVariables(1, "torque")
    program.AddQuadraticErrorCost(np.eye(1), np.array([0.4]), torque)
    program.AddBoundingBoxConstraint(-0.2, 0.2, torque)
    result = OsqpSolver().Solve(program)
    if not result.is_success():
        raise RuntimeError(str(result.get_solution_result()))
    solution = float(result.GetSolution(torque)[0])
    np.testing.assert_allclose(solution, 0.2, rtol=0, atol=5e-5)
    return solution


def main():
    """执行三项 CPU 断言，并输出带单位的比较指标。"""
    model = Pendulum()
    initial = (0.3, 0.0)
    reference = simulate(model, initial, dt=1e-4, steps=10_000)[-1]
    actual = simulate_drake(model, initial, duration_s=1.0)
    np.testing.assert_allclose(actual, reference, rtol=0, atol=1e-4)
    difference = np.abs(np.subtract(actual, reference))
    print(json.dumps({"drake": version("drake"), "duration_s": 1.0,
                      "angle_rad": actual[0], "speed_radps": actual[1],
                      "angle_error_rad": difference[0], "speed_error_radps": difference[1],
                      "analytic_gradient_match": check_autodiff(model, initial[0]),
                      "bounded_torque_nm": check_torque_bound()}, indent=2))


if __name__ == "__main__":
    main()
