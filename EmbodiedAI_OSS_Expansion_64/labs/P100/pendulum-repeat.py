#!/usr/bin/env python3
"""从相同初态独立重复上游 Newton 双摆仿真。"""

import json
import os
from pathlib import Path

import newton
from newton.examples.basic.example_basic_pendulum import Example
import numpy as np
import warp


def simulate(steps):
    """从独立的 CPU 初态进入原版 Example 并保存每步刚体位姿。"""
    with warp.ScopedDevice("cpu"):
        viewer = newton.viewer.ViewerNull(num_frames=steps)
        pendulum = Example(viewer, None)
        initial = pendulum.state_0.body_q.numpy().copy()
        trace = [initial]
        for _ in range(steps):
            pendulum.step()
            trace.append(pendulum.state_0.body_q.numpy().copy())
        pendulum.test_final()
    return np.asarray(trace)


def main():
    """验证 100 帧出现实际运动、结果有限且独立复跑重合。"""
    steps = 100
    first, repeated = simulate(steps), simulate(steps)
    assert first.shape == (steps + 1, 2, 7) and np.isfinite(first).all()
    gap = float(np.max(np.abs(first - repeated)))
    travel = float(np.linalg.norm(first[-1, :, :3] - first[0, :, :3], axis=1).max())
    result = {"frames": steps, "rigid_bodies": first.shape[1],
              "repeat_max_abs_error": gap, "body_travel_max_m": travel,
              "minimum_final_z_m": float(first[-1, :, 2].min())}
    payload = json.dumps(result, ensure_ascii=False)
    (Path(os.environ["EW_RUN_DIR"]) / "metrics.json").write_text(payload + "\n")
    print(payload)
    assert gap <= 2e-6 and travel > 0.1


if __name__ == "__main__":
    main()
