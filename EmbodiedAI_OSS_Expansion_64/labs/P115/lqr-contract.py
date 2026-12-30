#!/usr/bin/env python3
"""核对 Crocoddyl LQR 的离散推进、求解收敛及重复性。"""

import argparse
import json
import os
from pathlib import Path

import crocoddyl
import numpy as np


def model_of():
    """建立位置和速度两个状态、一个加速度输入的离散系统。"""
    a = np.array([[1.0, 0.1], [0.0, 1.0]])
    b = np.array([[0.005], [0.1]])
    q, r = np.diag([4.0, 1.0]), np.array([[0.2]])
    model = crocoddyl.ActionModelLQR(a, b, q, r, np.zeros((2, 1)),
                                    np.zeros(2), np.zeros(2), np.zeros(1))
    return model, a, b


def solve(model):
    """从固定初值构造 shooting 问题并在 CPU 上执行 FDDP。"""
    x0 = np.array([1.0, 0.0])
    problem = crocoddyl.ShootingProblem(x0, [model] * 60, model)
    solver = crocoddyl.SolverFDDP(problem)
    passed = solver.solve([], [], 25, False)
    return bool(passed), np.array(solver.xs), np.array(solver.us), float(solver.cost)


def main():
    """先校验单步离散模型，再检查整段有限解。"""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--offline", action="store_true")
    args = parser.parse_args()
    model, a, b = model_of()
    if args.offline:
        x, u = np.array([0.2, -0.3]), np.array([0.4])
        data = model.createData()
        model.calc(data, x, u)
        np.testing.assert_allclose(data.xnext, a @ x + b @ u, rtol=0, atol=1e-12)
        print(f"step next={data.xnext.tolist()}")
        return
    ok, states, controls, cost = solve(model)
    again, state_repeat, control_repeat, _ = solve(model_of()[0])
    assert ok and again and np.isfinite(states).all() and np.isfinite(controls).all()
    assert states.shape == (61, 2) and controls.shape == (60, 1)
    assert np.linalg.norm(states[-1]) < 0.05
    error = max(np.max(np.abs(states - state_repeat)), np.max(np.abs(controls - control_repeat)))
    assert error < 1e-10
    metrics = {"nodes": len(controls), "terminal_state_norm": float(np.linalg.norm(states[-1])),
               "cost": cost, "repeat_max_abs_error": float(error)}
    output = json.dumps(metrics, ensure_ascii=False)
    (Path(os.environ["EW_RUN_DIR"]) / "metrics.json").write_text(output + "\n")
    print(output)


if __name__ == "__main__":
    main()
