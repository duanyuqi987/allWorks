"""用固定的 Unitree 场景做无窗口步进并核对电机传感器布局。"""

import argparse
import json
from pathlib import Path
import runpy

import mujoco
import numpy as np


SCENES = {"go2": ("scene.xml", 12), "g1": ("scene.xml", 29)}
STEPS = 100


def motor_joint_ids(model):
    """确认每路电机都有位置、速度和力矩三个连续的一维传感器。"""
    count = model.nu
    expected_types = np.repeat([
        mujoco.mjtSensor.mjSENS_JOINTPOS, mujoco.mjtSensor.mjSENS_JOINTVEL,
        mujoco.mjtSensor.mjSENS_JOINTACTFRC,
    ], count)
    joint_ids = model.actuator_trnid[:, 0]
    np.testing.assert_array_equal(model.sensor_type[:3 * count], expected_types)
    np.testing.assert_array_equal(model.sensor_dim[:3 * count], np.ones(3 * count, dtype=int))
    np.testing.assert_array_equal(model.sensor_adr[:3 * count], np.arange(3 * count))
    np.testing.assert_array_equal(model.sensor_objid[:3 * count], np.tile(joint_ids, 3))
    return joint_ids


def load_scene(bundle, robot, step_s):
    """打开上游未经修改的场景，应用上游 Python 仿真的时间步。"""
    relative, actuators = SCENES[robot]
    model = mujoco.MjModel.from_xml_path(str(bundle / "unitree_robots" / robot / relative))
    if model.nu != actuators:
        raise ValueError(f"{robot} 执行器数量与 IDL 验收场景不符")
    model.opt.timestep = step_s
    return model


def step_scene(model, motor_ids):
    """从上游默认姿态执行短物理步进，并核对真实关节测量。"""
    data = mujoco.MjData(model)
    mujoco.mj_forward(model, data)
    initial_q = data.qpos.copy()
    peak_ground_force = 0.0
    scratch_force = np.empty(6)
    floor = model.geom("floor").id
    for _ in range(STEPS):
        mujoco.mj_step(model, data)
        for index, contact in enumerate(data.contact):
            if floor in (contact.geom1, contact.geom2):
                mujoco.mj_contactForce(model, data, index, scratch_force)
                peak_ground_force = max(peak_ground_force, float(scratch_force[0]))
    mujoco.mj_forward(model, data)
    verify_state(model, data, motor_ids)
    return data, initial_q, peak_ground_force


def verify_state(model, data, motor_ids):
    """用 MuJoCo 状态数组对照 SDK 读取的运动学和力矩测量。"""
    count = model.nu
    assert np.isfinite(data.qpos).all() and np.isfinite(data.qvel).all()
    assert np.isfinite(data.sensordata).all()
    np.testing.assert_allclose(data.sensordata[:count], data.qpos[model.jnt_qposadr[motor_ids]], atol=1e-12)
    np.testing.assert_allclose(
        data.sensordata[count:2 * count], data.qvel[model.jnt_dofadr[motor_ids]], atol=1e-12,
    )
    np.testing.assert_allclose(
        data.sensordata[2 * count:3 * count], data.qfrc_actuator[model.jnt_dofadr[motor_ids]], atol=1e-12,
    )
    assert abs(np.linalg.norm(data.sensor("imu_quat").data) - 1.0) < 1e-8


def scene_metrics(bundle, robot, step_s):
    """汇总尺寸、运动、时间和地面接触，保留官方模型入口。"""
    model = load_scene(bundle, robot, step_s)
    motors = motor_joint_ids(model)
    data, initial_q, peak_ground_force = step_scene(model, motors)
    repeated, _, _ = step_scene(model, motors)
    np.testing.assert_array_equal(data.qpos, repeated.qpos)
    np.testing.assert_array_equal(data.qvel, repeated.qvel)
    assert abs(data.time - STEPS * step_s) < 1e-12
    return {
        "scene": f"unitree_robots/{robot}/{SCENES[robot][0]}", "nq": model.nq, "nv": model.nv,
        "actuators": model.nu, "sensors": model.nsensor, "sensor_data_size": model.nsensordata,
        "step_s": step_s, "steps": STEPS, "elapsed_s": data.time,
        "initial_base_z_m": float(initial_q[2]), "final_base_z_m": float(data.qpos[2]),
        "peak_ground_normal_n": peak_ground_force, "repeat_max_state_difference": 0.0,
        "actuator_joint_names": [model.joint(int(idx)).name for idx in motors],
        "final_motor_q": data.sensordata[:model.nu].tolist(),
    }


def main():
    """执行固定场景并把实际结果写入运行目录。"""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bundle", type=Path, required=True)
    parser.add_argument("--config", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    step_s = runpy.run_path(str(args.config))["SIMULATE_DT"]
    reports = {robot: scene_metrics(args.bundle, robot, step_s) for robot in SCENES}
    payload = json.dumps(reports, indent=2, allow_nan=False)
    args.output.write_text(payload + "\n", encoding="utf-8")
    print(payload, flush=True)


if __name__ == "__main__":
    main()
