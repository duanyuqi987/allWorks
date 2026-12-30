"""用 PyBullet DIRECT 运行合成的小球接触和滑动关节。"""

import json
from importlib.metadata import version

import pybullet as p

from demo import GRAVITY_MPS2, simulate_drop


DT = 1.0 / 240.0
RADIUS_M = 0.05
TARGET_M = 0.2
STEPS = 480


def make_slider(client: int, sphere: int) -> int:
    """创建固定基座上的单自由度竖直滑动关节，位置单位为米。"""
    slider = p.createMultiBody(
        baseMass=0.0, basePosition=[1.0, 0.0, 0.5], linkMasses=[0.1],
        linkCollisionShapeIndices=[sphere], linkVisualShapeIndices=[-1],
        linkPositions=[[0.0, 0.0, 0.0]], linkOrientations=[[0.0, 0.0, 0.0, 1.0]],
        linkInertialFramePositions=[[0.0, 0.0, 0.0]],
        linkInertialFrameOrientations=[[0.0, 0.0, 0.0, 1.0]],
        linkParentIndices=[0], linkJointTypes=[p.JOINT_PRISMATIC],
        linkJointAxis=[[0.0, 0.0, 1.0]], physicsClientId=client,
    )
    p.setJointMotorControl2(slider, 0, p.POSITION_CONTROL, targetPosition=TARGET_M,
                            force=25.0, physicsClientId=client)
    return slider


def simulate(client: int, sphere: int, floor: int) -> tuple[float, float]:
    """推进固定步数，返回首次地面接触时刻及末步法向力。"""
    first_contact_s = None
    for tick in range(1, STEPS + 1):
        p.stepSimulation(physicsClientId=client)
        contacts = p.getContactPoints(bodyA=sphere, bodyB=floor, physicsClientId=client)
        if contacts and first_contact_s is None:
            first_contact_s = tick * DT
    if first_contact_s is None or not contacts:
        raise RuntimeError("未观测到稳定接触")
    normal_force_n = sum(contact[9] for contact in contacts)
    return first_contact_s, normal_force_n


def verify_invalid_joint(client: int, slider: int):
    """断言 SDK 拒绝用超范围索引查询关节。"""
    try:
        p.getJointState(slider, 99, physicsClientId=client)
    except p.error:
        return
    raise AssertionError("PyBullet 未拒绝越界关节索引")


def run_case(client: int) -> dict:
    """装配两个独立对象，执行接触和位置伺服断言。"""
    p.setGravity(0.0, 0.0, -GRAVITY_MPS2, physicsClientId=client)
    p.setTimeStep(DT, physicsClientId=client)
    plane_shape = p.createCollisionShape(p.GEOM_PLANE, physicsClientId=client)
    sphere_shape = p.createCollisionShape(p.GEOM_SPHERE, radius=RADIUS_M, physicsClientId=client)
    floor = p.createMultiBody(baseMass=0.0, baseCollisionShapeIndex=plane_shape, physicsClientId=client)
    sphere = p.createMultiBody(baseMass=1.0, baseCollisionShapeIndex=sphere_shape,
                               basePosition=[0.0, 0.0, 1.0], physicsClientId=client)
    slider = make_slider(client, sphere_shape)
    first_contact_s, normal_force_n = simulate(client, sphere, floor)
    position, _ = p.getBasePositionAndOrientation(sphere, physicsClientId=client)
    joint_position_m = p.getJointState(slider, 0, physicsClientId=client)[0]
    reference = simulate_drop(DT, STEPS, RADIUS_M)
    assert abs(first_contact_s - reference["first_contact_s"]) < 0.03
    assert abs(position[2] - RADIUS_M) < 0.002
    assert abs(normal_force_n - GRAVITY_MPS2) < 0.1
    assert abs(joint_position_m - TARGET_M) < 0.002
    verify_invalid_joint(client, slider)
    return {"first_contact_s": first_contact_s, "end_height_m": position[2],
            "normal_force_n": normal_force_n, "joint_position_m": joint_position_m,
            "joint_error_m": abs(joint_position_m - TARGET_M), "invalid_joint_rejected": True}


def main():
    """退出时释放当前本地物理客户端，输出确定的场景指标。"""
    client = p.connect(p.DIRECT)
    if client < 0:
        raise RuntimeError("无法启动 PyBullet DIRECT 客户端")
    try:
        metrics = run_case(client)
        print(json.dumps({"pybullet": version("pybullet"), "mode": "DIRECT", "steps": STEPS,
                          "dt_s": DT, **metrics}, indent=2))
    finally:
        p.disconnect(physicsClientId=client)


if __name__ == "__main__":
    main()
