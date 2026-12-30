"""验证两帧官方 RGB-D 输出格式、位姿构造及帧间变化。"""

import json
import math
import os
import sys
from pathlib import Path

import cv2
import numpy as np


def validate_pose(path):
    """读取对象到相机的 SE(3) 矩阵并检查约束。"""
    matrix = np.loadtxt(path)
    assert matrix.shape == (4, 4) and np.isfinite(matrix).all(), path
    np.testing.assert_allclose(matrix[3], [0.0, 0.0, 0.0, 1.0], rtol=0, atol=1e-6)
    rotation = matrix[:3, :3]
    np.testing.assert_allclose(rotation.T @ rotation, np.eye(3), rtol=0, atol=1e-4)
    assert abs(np.linalg.det(rotation) - 1.0) < 1e-4 and matrix[2, 3] > 0.0, path
    return matrix


def verify_inputs(scene, frames):
    """检查内参与首帧掩膜中有效深度像素，并返回实际有效点数量。"""
    intrinsic = np.loadtxt(scene / "cam_K.txt")
    assert intrinsic.shape == (3, 3) and intrinsic[0, 0] > 0 and intrinsic[1, 1] > 0
    depth = cv2.imread(str(scene / "depth" / frames[0].name), cv2.IMREAD_UNCHANGED)
    mask = cv2.imread(str(scene / "masks" / frames[0].name), cv2.IMREAD_UNCHANGED)
    if mask.ndim == 3:
        mask = np.any(mask != 0, axis=2)
    assert mask.shape == depth.shape
    valid = int(np.count_nonzero((mask != 0) & (depth > 0)))
    assert valid >= 4
    return valid


def main():
    """要求真实登记和跟踪日志均出现，并输出位姿与输入摘要。"""
    scene, output = map(Path, sys.argv[1:])
    run = Path(os.environ["EW_RUN_DIR"])
    trace = (run / "stderr.log").read_text()
    assert "sorted scores:" in trace and "pose done" in trace and "valid too small" not in trace
    frames = sorted((scene / "rgb").glob("*.png"))
    poses = sorted(output.glob("*.txt"))
    assert len(frames) == len(poses) == 2 and [item.stem for item in frames] == [item.stem for item in poses]
    first, second = map(validate_pose, poses)
    relative_rotation = first[:3, :3].T @ second[:3, :3]
    cosine = float(np.clip((np.trace(relative_rotation) - 1.0) / 2.0, -1.0, 1.0))
    metrics = {"frames": [item.stem for item in frames], "registered": True, "tracked": True,
               "initial_mask_valid_depth_px": verify_inputs(scene, frames),
               "translation_m": [first[:3, 3].tolist(), second[:3, 3].tolist()],
               "delta_translation_m": float(np.linalg.norm(second[:3, 3] - first[:3, 3])),
               "delta_rotation_deg": math.degrees(math.acos(cosine))}
    (run / "metrics.json").write_text(json.dumps(metrics, indent=2) + "\n")
    print(json.dumps(metrics))


if __name__ == "__main__":
    main()
