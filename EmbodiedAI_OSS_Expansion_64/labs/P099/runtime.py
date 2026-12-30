"""测量固定源码的 CPU 球面落体和实际接触。"""

import json
from math import isfinite
from os import environ
from pathlib import Path

import genesis as gs


DT = 0.005
STEPS = 160
RADIUS = 0.05
INITIAL_Z = 0.5


def falling_sphere():
    """创建无窗口、只含几何基元的刚体仿真。"""
    scene = gs.Scene(show_viewer=False, sim_options=gs.options.SimOptions(dt=DT))
    plane = scene.add_entity(gs.morphs.Plane())
    ball = scene.add_entity(gs.morphs.Sphere(radius=RADIUS, pos=(0.0, 0.0, INITIAL_Z)))
    scene.build()
    return scene, plane, ball


def measure(scene, plane, ball):
    """逐步记录球心高度和真实法向接触，并验证触地及最终高度。"""
    trace = []
    for step in range(1, STEPS + 1):
        scene.step()
        height = float(ball.get_pos()[2])
        contacts = len(ball.get_contacts(with_entity=plane)["position"]) if height < 2 * RADIUS else 0
        trace.append({"time_s": step * DT, "height_m": height, "contacts": contacts})
    assert all(isfinite(sample["height_m"]) for sample in trace)
    first = next(sample for sample in trace if sample["contacts"] > 0)
    assert 0.25 < first["time_s"] < 0.38
    assert abs(trace[-1]["height_m"] - RADIUS) <= 0.01
    return first, trace


def main():
    """写入实测接触、末帧高度及完整数值轨迹。"""
    output = Path(environ["EW_RUN_DIR"])
    gs.init(backend=gs.cpu, seed=99)
    try:
        first, trace = measure(*falling_sphere())
        result = {"genesis": gs.__version__, "module": gs.__file__, "backend": gs.backend.name, "dt_s": DT,
                  "steps": STEPS, "first_contact": first, "final_height_m": trace[-1]["height_m"]}
        (output / "trajectory.json").write_text(json.dumps(trace) + "\n")
        (output / "result.json").write_text(json.dumps(result, indent=2) + "\n")
        print(json.dumps(result))
    finally:
        gs.destroy()


if __name__ == "__main__":
    main()
