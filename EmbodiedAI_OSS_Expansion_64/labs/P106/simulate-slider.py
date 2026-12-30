#!/usr/bin/env python3
"""用 PhysX CPU 推进滑轨和接触，用离屏相机检查 RGB-D 坐标。"""

import argparse
import json
import os
from pathlib import Path

import numpy as np
from PIL import Image
import sapien


LIMIT_M = 0.30
HALF_SIZE = (0.03, 0.18, 0.12)
CAMERA_CENTER = [-2.0, 0.0, 0.65]
STEPS = 300


def make_slider(scene, render):
    """创建固定根和沿相机前向移动的单轴滑块。"""
    builder = scene.create_articulation_builder()
    builder.set_initial_pose(sapien.Pose([0.0, 0.0, 0.65]))
    root = builder.create_link_builder()
    slider = builder.create_link_builder(root)
    slider.set_joint_properties("prismatic", [[0.0, LIMIT_M]], sapien.Pose(), sapien.Pose())
    slider.add_box_collision(half_size=HALF_SIZE)
    if render:
        slider.add_box_visual(half_size=HALF_SIZE, material=[0.1, 0.55, 0.85])
    articulation = builder.build(fix_root_link=True)
    articulation.set_qpos([0.0])
    # 检查定位误差时保持滑轨求解激活，避免默认休眠提前结束微小纠偏。
    articulation.set_sleep_threshold(0.0)
    joint = articulation.get_active_joints()[0]
    joint.friction = 0.0  # 标定场景使用理想无摩擦滑轨。
    joint.set_drive_properties(300, 55, force_limit=25)
    return articulation, joint


def make_contact_ball(scene):
    """在滑轨视野外放一个球，检查落地后的接触。"""
    scene.add_ground(0.0, render=False)
    builder = scene.create_actor_builder()
    builder.add_sphere_collision(radius=0.05)
    ball = builder.build(name="contact_ball")
    ball.set_pose(sapien.Pose([0.0, 0.65, 0.4]))
    return ball


def move_slider(scene, joint, articulation, target):
    """推进固定数量的物理步，并核对实际位置和机械行程。"""
    joint.set_drive_target(target)
    for _ in range(STEPS):
        scene.step()
    position = float(articulation.get_qpos()[0])
    assert -0.002 <= position <= LIMIT_M + 0.002, position
    assert abs(position - target) < 0.002, (position, target)
    return position


def make_camera(scene):
    """建立光轴沿世界 X 的离屏相机。"""
    scene.set_ambient_light([0.6, 0.6, 0.6])
    scene.add_directional_light([1, 1, -1], [0.5, 0.5, 0.5])
    camera = scene.add_camera("slider_rgbd", 128, 96, 1.0, 0.01, 8.0)
    camera.entity.pose = sapien.Pose(CAMERA_CENTER)
    return camera


def read_camera(scene, camera, output, panel_x):
    """比较光轴深度与滑块前表面，再把相机点投回像素。"""
    scene.update_render()
    camera.take_picture()
    rgb = np.asarray(camera.get_picture("Color"))[..., :3]
    xyz = np.asarray(camera.get_picture("Position"))[48, 64, :3]
    depth = -float(xyz[2])
    assert rgb.shape == (96, 128, 3) and np.isfinite(rgb).all()
    assert float(np.ptp(rgb)) > 0.1 and depth > 0.0
    world = np.asarray(camera.get_model_matrix()) @ np.r_[xyz, 1.0]
    assert abs(float(world[0]) - (panel_x - HALF_SIZE[0])) < 0.002
    uv = np.asarray(camera.get_intrinsic_matrix()) @ np.array([xyz[0], -xyz[1], depth])
    np.testing.assert_allclose(uv[:2] / uv[2], [64.5, 48.5], atol=1.0, rtol=0.0)
    Image.fromarray((np.clip(rgb, 0, 1) * 255).astype(np.uint8)).save(output)
    return depth


def run_trial(args, output):
    """记录虚拟滑轨开合、接触和可选的离屏深度。"""
    systems = [sapien.physx.PhysxCpuSystem()]
    if args.render:
        systems.append(sapien.render.RenderSystem())
    scene = sapien.Scene(systems)
    scene.set_timestep(1 / 240)
    slider, joint = make_slider(scene, args.render)
    ball = make_contact_ball(scene)
    camera = make_camera(scene) if args.render else None
    opened = move_slider(scene, joint, slider, args.open)
    depths = {}
    if camera is not None:
        depths["open"] = read_camera(scene, camera, output / "open-rgb.png", slider.links[-1].pose.p[0])
    closed = move_slider(scene, joint, slider, 0.0)
    if camera is not None:
        depths["closed"] = read_camera(scene, camera, output / "closed-rgb.png", slider.links[-1].pose.p[0])
        assert abs((depths["open"] - depths["closed"]) - (opened - closed)) < 0.002
    ball_height = float(ball.pose.p[2])
    contacts = len(scene.get_contacts())
    assert abs(ball_height - 0.05) < 0.002 and contacts >= 1
    return {"opened_m": opened, "closed_m": closed, "ball_height_m": ball_height,
            "contacts": contacts, "center_depths_m": depths, "steps": 2 * STEPS}


def main():
    """接受实验参数，并在启动物理仿真前拒绝超出行程的目标。"""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--open", type=float, default=0.20, help="开合目标，单位为米")
    parser.add_argument("--render", action="store_true", help="同时检查离屏 RGB-D")
    args = parser.parse_args()
    if not 0.0 <= args.open <= LIMIT_M:
        parser.error("开合目标超出 0 至 0.30 m 行程")
    output = Path(os.environ["EW_RUN_DIR"])
    metrics = json.dumps(run_trial(args, output), indent=2)
    (output / "metrics.json").write_text(metrics + "\n", encoding="utf-8")
    print(metrics)


if __name__ == "__main__":
    main()
