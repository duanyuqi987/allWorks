#!/usr/bin/env python3
"""在 PyBullet DIRECT 中执行项目的原版 Spot 站姿步进。"""

import json
import os
import sys
from pathlib import Path
from unittest.mock import patch
from xml.etree import ElementTree as ET

import numpy as np
import pybullet
import pybullet_data as bullet_assets
from pybullet_utils.bullet_client import BulletClient
from spotmicro.spot import Spot, pybullet_data


def stage_model(repo, run):
    """保留原 URDF 的模型定义，把程序包网格位置解析到固定 Git 树。"""
    original = repo / "spotmicro/util/pybullet_data/assets/urdf/spot.urdf"
    with original.open() as model:
        tree = ET.parse(model)
    parent = run / "asset-root/assets/urdf"
    parent.mkdir(parents=True)
    for element in tree.iter("mesh"):
        file = (repo / element.attrib["filename"].removeprefix("package://")).resolve()
        assert file.is_relative_to(repo) and file.is_file()
        element.set("filename", str(file))
    tree.write(parent / "spot.urdf")
    return parent.parent.parent


def stand(root):
    """加载上游 Spot 和原版站姿，执行 100 个本机物理步。"""
    client = BulletClient(connection_mode=pybullet.DIRECT)
    try:
        client.setTimeStep(0.002)
        client.setGravity(0, 0, -9.81)
        plane = client.loadURDF(str(Path(bullet_assets.getDataPath()) / "plane.urdf"))
        with patch.object(pybullet_data, "getDataPath", return_value=str(root)):
            robot = Spot(client, urdf_root=str(root), time_step=0.002, contacts=True)
            for _ in range(100):
                robot.Step(Spot.INIT_POSES["stand"])
        motors = np.asarray(robot.GetMotorAngles())
        position = np.asarray(robot.GetBasePosition())
        contacts = client.getContactPoints(robot.quadruped, plane)
        assert motors.shape == (12,) and np.all(np.isfinite(motors))
        assert np.isfinite(position).all() and position[2] > 0.0
        return {"steps": 100, "motors": len(motors), "base_height_m": float(position[2]),
                "contacts": len(contacts), "virtual_time_s": robot.GetTimeSinceReset()}
    finally:
        client.disconnect()


def main():
    """保存站姿、接触与实际虚拟时间，支持离线重复核对。"""
    run = Path(os.environ["EW_RUN_DIR"]).resolve()
    repo = Path(os.environ["EW_REPO"]).resolve()
    model = stage_model(repo, run)
    data = stand(model)
    if sys.argv[1:] == ["--repeat"]:
        repeated = stand(model)
        data["repeat_height_error_m"] = abs(repeated["base_height_m"] - data["base_height_m"])
        assert data["repeat_height_error_m"] < 1e-8 and repeated["contacts"] == data["contacts"] > 0
    assert abs(data["virtual_time_s"] - 0.2) < 1e-8
    output = json.dumps(data, ensure_ascii=False)
    (run / "metrics.json").write_text(output + "\n")
    print(output)


if __name__ == "__main__":
    main()
