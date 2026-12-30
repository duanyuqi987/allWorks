"""使用真实 MuJoCo API 验证自由落体、接触、摆杆能量和模型导入。"""

import argparse
import csv
import json
import math
from pathlib import Path
from time import perf_counter

import mujoco
import numpy as np

from demo import BALL_RADIUS, GRAVITY, INITIAL_HEIGHT, LENGTH, MASS, fall_state, pendulum_energy, step_count


MODELS = Path(__file__).resolve().parent / "models"
DROP_DURATION = 1.0
PENDULUM_DURATION = 6.0
INITIAL_ANGLE = 0.8


def floor_normal_force(model, data, collision_geoms, work_buffer):
    """读取球与地面实际接触的法向力分量，返回合力，单位为牛。"""
    force = 0.0
    for index in range(data.ncon):
        if set(data.contact[index].geom) == collision_geoms:
            mujoco.mj_contactForce(model, data, index, work_buffer)
            force += float(work_buffer[0])
    return force


def step_and_refresh(model, data):
    """推进一步，并把派生传感器、能量和接触刷新到步后状态。"""
    mujoco.mj_step(model, data)
    mujoco.mj_forward(model, data)


def simulate_drop(timestep_s, contact=True):
    """运行一秒球形刚体，返回轨迹和实测耗时。"""
    model = mujoco.MjModel.from_xml_path(str(MODELS / "ball.xml"))
    model.opt.timestep = timestep_s
    if not contact:
        model.opt.disableflags |= int(mujoco.mjtDisableBit.mjDSBL_CONTACT)
    data = mujoco.MjData(model)
    geoms = {model.geom("floor").id, model.geom("ball_geom").id}
    force_buffer = np.zeros(6)
    trace = []
    start = perf_counter()
    for _ in range(step_count(DROP_DURATION, timestep_s)):
        step_and_refresh(model, data)
        trace.append((float(data.time), float(data.qpos[2]), float(data.qvel[2]),
                      float(data.sensordata[2]), floor_normal_force(model, data, geoms, force_buffer)))
    return trace, perf_counter() - start


def drop_metrics(trace, wall_s):
    """度量无接触阶段误差以及与地板相互作用的实际时刻和力。"""
    precontact = [row for row in trace if row[0] <= 0.35]
    contact_times = [time_s for time_s, _, _, _, force in trace if force > 1e-6]
    rmse = math.sqrt(sum((height - fall_state(time_s)[0])**2 for time_s, height, *_ in precontact) / len(precontact))
    return {
        "steps": len(trace),
        "wall_s": wall_s,
        "precontact_height_rmse_m": rmse,
        "sensor_max_error_m": max(abs(height - sense) for _, height, _, sense, _ in trace),
        "first_positive_contact_s": contact_times[0] if contact_times else None,
        "contact_steps": len(contact_times),
        "minimum_height_m": min(row[1] for row in trace),
        "last_height_m": trace[-1][1],
        "last_normal_force_n": trace[-1][4],
    }


def require_floor_contact(result):
    """验证实测接触时序与最终法向力，缺失时明确失败。"""
    if result["first_positive_contact_s"] is None:
        raise AssertionError("未观测到地板的正法向接触力")
    ideal_impact = math.sqrt(2.0 * (INITIAL_HEIGHT - BALL_RADIUS) / GRAVITY)
    if abs(result["first_positive_contact_s"] - ideal_impact) > 0.005:
        raise AssertionError(f"接触时刻与解析落地时刻相差超过 5 ms：{result}")
    if not (0.04 < result["last_height_m"] < 0.06 and abs(result["last_normal_force_n"] - MASS * GRAVITY) < 0.2):
        raise AssertionError(f"稳定时的高度或法向力异常：{result}")


def pendulum_model(filename, integrator, timestep_s):
    """以统一的步长、积分器和能量计算开关编译摆杆模型。"""
    model = mujoco.MjModel.from_xml_path(str(MODELS / filename))
    model.opt.timestep = timestep_s
    model.opt.integrator = getattr(mujoco.mjtIntegrator, f"mjINT_{integrator}")
    model.opt.enableflags |= int(mujoco.mjtEnableBit.mjENBL_ENERGY)
    if model.nq != 1 or model.nv != 1 or model.joint("hinge").id != 0:
        raise AssertionError(f"编译出的铰链自由度不一致：{filename}")
    return model


def pendulum_sample(data):
    """读取关节和机械能，将 MuJoCo 势能换算为最低点零位。"""
    angle, speed = float(data.qpos[0]), float(data.qvel[0])
    energy = float(data.energy.sum()) + MASS * GRAVITY * LENGTH
    return (float(data.time), angle, speed, energy, pendulum_energy(angle, speed))


def simulate_pendulum(filename, integrator, timestep_s, duration_s=PENDULUM_DURATION):
    """运行无阻尼单摆并记录关节、能量与耗时。"""
    model = pendulum_model(filename, integrator, timestep_s)
    data = mujoco.MjData(model)
    data.qpos[0] = INITIAL_ANGLE
    mujoco.mj_forward(model, data)
    trace = [pendulum_sample(data)]
    start = perf_counter()
    for _ in range(step_count(duration_s, timestep_s)):
        step_and_refresh(model, data)
        trace.append(pendulum_sample(data))
    return trace, perf_counter() - start


def pendulum_metrics(trace, wall_s):
    """计算机械能漂移及对解析能量的误差。"""
    initial_energy = trace[0][3]
    return {
        "steps": len(trace) - 1,
        "wall_s": wall_s,
        "initial_energy_j": initial_energy,
        "max_relative_energy_error": max(abs(row[3] - initial_energy) for row in trace) / initial_energy,
        "max_energy_reference_error_j": max(abs(row[3] - row[4]) for row in trace),
    }


def compare_model_formats():
    """在相同积分设置下比对两个模型实测的铰链轨迹。"""
    mjcf, _ = simulate_pendulum("pendulum.xml", "RK4", 0.005, 1.0)
    urdf, _ = simulate_pendulum("pendulum.urdf", "RK4", 0.005, 1.0)
    difference = np.abs(np.asarray(mjcf)[:, 1:3] - np.asarray(urdf)[:, 1:3])
    return {"angle_max_delta_rad": float(difference[:, 0].max()), "velocity_max_delta_rad_s": float(difference[:, 1].max())}


def collect_drops():
    """运行同一球形模型的两个步长，并核验正法向接触。"""
    results = {}
    for timestep_s in (0.002, 0.001):
        metrics = drop_metrics(*simulate_drop(timestep_s))
        require_floor_contact(metrics)
        results[str(timestep_s)] = metrics
    return results


def collect_pendulums():
    """在两组步长分别运行 Euler 与 RK4，保留全部采样。"""
    results, traces = {}, []
    for integrator in ("EULER", "RK4"):
        for timestep_s in (0.01, 0.005):
            trace, wall_s = simulate_pendulum("pendulum.xml", integrator, timestep_s)
            results[f"{integrator}-{timestep_s}"] = pendulum_metrics(trace, wall_s)
            traces.extend((integrator, timestep_s, *row) for row in trace)
    return results, traces


def write_results(output, metrics, rows):
    """在运行目录保留可复核的能量轨迹和汇总指标。"""
    (output / "metrics.json").write_text(json.dumps(metrics, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    with (output / "pendulum_trace.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.writer(stream)
        writer.writerow(("integrator", "dt_s", "time_s", "angle_rad", "velocity_rad_s", "engine_energy_j", "reference_energy_j"))
        writer.writerows(rows)


def official_model_smoke(path):
    """载入上游的完整模型，用相同 SDK 验证无头步进和状态有效性。"""
    model = mujoco.MjModel.from_xml_path(str(path))
    data = mujoco.MjData(model)
    for _ in range(50):
        step_and_refresh(model, data)
    if data.time <= 0 or not np.isfinite(data.qpos).all() or not np.isfinite(data.qvel).all():
        raise AssertionError("上游模型的仿真状态无效")
    return {"model": path.name, "steps": 50, "simulated_s": float(data.time),
            "qpos_size": model.nq, "qvel_size": model.nv, "actuators": model.nu}


def main():
    """执行完整真实引擎实验，并在指定目录写入证据。"""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--official-model", type=Path)
    args = parser.parse_args()
    drops = collect_drops()
    pendulums, traces = collect_pendulums()
    metrics = {"level": "L1", "engine": mujoco.mj_versionString(), "free_fall": drops,
               "pendulum": pendulums, "formats": compare_model_formats()}
    if args.official_model is not None:
        metrics["official_model"] = official_model_smoke(args.official_model)
    write_results(args.output, metrics, traces)
    print(json.dumps(metrics, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
