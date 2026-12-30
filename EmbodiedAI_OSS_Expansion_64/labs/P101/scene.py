"""在无头 Isaac Sim 中测量 USD 立方体落地和 PhysX 接触力。"""

import json
import os
from pathlib import Path

from drop_reference import CUBE_EDGE, INITIAL_HEIGHT, PHYSICS_DT, contact_time, free_fall
from isaacsim import SimulationApp

STEPS = 240
EARLY_STEPS = 12


def build_scene():
    """把一公斤立方体及水平碰撞面加入无外部资产的 USD 场景。"""
    import numpy as np
    import omni.usd
    from isaacsim.core.api import World
    from isaacsim.core.api.objects import DynamicCuboid
    from isaacsim.core.prims import RigidPrim
    from pxr import Gf, PhysicsSchemaTools

    world = World(physics_dt=PHYSICS_DT, rendering_dt=PHYSICS_DT, stage_units_in_meters=1.0, device="cpu")
    stage = omni.usd.get_context().get_stage()
    PhysicsSchemaTools.addGroundPlane(stage, "/World/Ground", "Z", 20, Gf.Vec3f(0), Gf.Vec3f(0.5))
    cube = world.scene.add(DynamicCuboid(
        prim_path="/World/Cube", name="cube", position=np.array([0.0, 0.0, INITIAL_HEIGHT]),
        size=CUBE_EDGE, mass=1.0, color=np.array([0.25, 0.50, 0.75]),
    ))
    contacts = world.scene.add(RigidPrim("/World/Cube", name="cube_contact", track_contact_forces=True))
    world.reset()
    cube.set_linear_velocity(np.zeros(3))
    return world, cube, contacts, stage


def measure(world, cube, contacts):
    """读取实际质心高度、垂直速度及竖直净接触力。"""
    import numpy as np

    trace = []
    for step in range(STEPS + 1):
        if step:
            world.step(render=False)
        position, _ = cube.get_world_pose()
        force = 0.0 if step == 0 else contacts.get_net_contact_forces(dt=PHYSICS_DT)[0, 2]
        trace.append([float(position[2]), float(cube.get_linear_velocity()[2]), float(force)])
    result = np.array(trace)
    assert np.isfinite(result).all(), "PhysX 轨迹包含非有限值"
    return result


def summarize(trace):
    """以自由落体、初次触地及静止支撑三个条件验收实跑轨迹。"""
    import numpy as np

    expected_height, _ = free_fall(EARLY_STEPS * PHYSICS_DT)
    assert abs(trace[EARLY_STEPS, 0] - expected_height) < 0.01, "碰撞前轨迹偏离自由落体基线"
    contacted = np.flatnonzero(trace[:, 2] > 1.0)
    assert contacted.size, "未测得正向接触力"
    first_contact = int(contacted[0]) * PHYSICS_DT
    assert abs(first_contact - contact_time()) < 0.04, "触地时刻与基线相差过大"
    height, speed, force = map(float, trace[-1])
    mean_force = float(np.mean(trace[-30:, 2]))
    assert abs(height - CUBE_EDGE / 2) < 0.01 and abs(speed) < 0.02, "立方体未稳定停在地面"
    assert 8 < mean_force < 12, "静止平均支撑力与一公斤自重不符"
    return {"physics_device": "cpu", "steps": STEPS, "step_s": PHYSICS_DT,
            "initial_z_m": float(trace[0, 0]), "initial_z_speed_m_s": float(trace[0, 1]),
            "early_z_m": float(trace[EARLY_STEPS, 0]),
            "reference_early_z_m": expected_height, "first_contact_s": first_contact,
            "reference_contact_s": contact_time(), "final_z_m": height, "final_z_speed_m_s": speed,
            "final_vertical_contact_n": force, "late_mean_vertical_contact_n": mean_force}


def main():
    """关闭 Kit 前输出可追踪指标与合成场景。"""
    app = SimulationApp({"headless": True, "fast_shutdown": False})
    try:
        output = Path(os.environ["P101_METRICS"])
        world, cube, contacts, stage = build_scene()
        initial_step = world.current_time_step_index
        trace = measure(world, cube, contacts)
        output.with_name("trace.json").write_text(json.dumps({
            "physics_dt": world.get_physics_dt(),
            "rendering_dt": world.get_rendering_dt(),
            "steps_elapsed": world.current_time_step_index - initial_step,
            "columns": ["z_m", "vertical_speed_m_s", "vertical_contact_n"],
            "samples": trace.tolist(),
        }, allow_nan=False) + "\n", encoding="utf-8")
        assert world.current_time_step_index - initial_step == STEPS
        assert abs(trace[0, 1]) < 1e-6, "正式采样须由静止释放"
        metrics = summarize(trace)
        assert stage.Export(str(output.with_name("synthetic_drop.usda")))
        payload = json.dumps(metrics, indent=2, allow_nan=False)
        output.write_text(payload + "\n", encoding="utf-8")
        print(payload, flush=True)
    finally:
        app.close()


if __name__ == "__main__":
    main()
