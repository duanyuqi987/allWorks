#!/usr/bin/env python3
"""验证 Pinocchio 机械臂的正逆动力学和质量矩阵。"""

import json
import os
from pathlib import Path

import numpy as np
import pinocchio as pin


def main():
    """在 16 个固定输入上检验 RNEA 与 ABA 的反演。"""
    rng = np.random.default_rng(2026)
    model = pin.buildSampleModelManipulator()
    residuals, mass_minima = [], []
    for _ in range(16):
        q = rng.uniform(-0.4, 0.4, model.nq)
        velocity, acceleration = rng.normal(size=(2, model.nv))
        torque = pin.rnea(model, model.createData(), q, velocity, acceleration)
        recovered = pin.aba(model, model.createData(), q, velocity, torque)
        residuals.append(float(np.abs(recovered - acceleration).max()))
        mass = pin.crba(model, model.createData(), q)
        symmetric_mass = np.triu(mass) + np.triu(mass, 1).T
        mass_minima.append(float(np.linalg.eigvalsh(symmetric_mass).min()))
    assert max(residuals) < 1e-9 and min(mass_minima) > 0
    metrics = {"samples": len(residuals), "nq": model.nq, "nv": model.nv,
               "max_acceleration_residual": max(residuals), "smallest_mass_eigenvalue": min(mass_minima)}
    payload = json.dumps(metrics, ensure_ascii=False)
    (Path(os.environ["EW_RUN_DIR"]) / "metrics.json").write_text(payload + "\n")
    print(payload)


if __name__ == "__main__":
    main()
