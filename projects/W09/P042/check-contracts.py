#!/usr/bin/env python3
"""以合成输入调用上游的原生聚类、深度 CUDA 内核和位姿初始化。"""

import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(sys.argv[1]).resolve()))
from estimater import FoundationPose, dr, erode_depth, mycpp


def check_rotation_candidates():
    """重合姿态合并，保留角度和距离越过聚类门限的候选。"""
    identity = np.eye(4, dtype=np.float32)
    rotated = identity.copy()
    rotated[:2, :2] = [[0.0, -1.0], [1.0, 0.0]]
    displaced = identity.copy()
    displaced[0, 3] = 0.2
    candidates = np.stack([identity, identity, rotated, displaced])
    clusters = mycpp.cluster_poses(15, 0.05, candidates, identity[None])
    np.testing.assert_allclose(clusters, [identity, rotated, displaced])
    return len(clusters)


def check_depth_filter():
    """调用 Warp CUDA 腐蚀内核，强制去除孤立离群像素。"""
    depth = np.full((9, 9), 0.6, dtype=np.float32)
    depth[4, 4] = 1.2
    filtered = erode_depth(depth, radius=1, device="cuda")
    expected = depth.copy()
    expected[4, 4] = 0
    np.testing.assert_allclose(filtered, expected)
    return float(filtered[4, 4])


def check_registration_inputs():
    """验证反投影平移和无掩膜像素时的上游提前返回及跟踪拒绝。"""
    estimator = FoundationPose.__new__(FoundationPose)
    estimator.debug = 0
    estimator.pose_last = None
    estimator.glctx = dr.RasterizeCudaContext()
    depth = np.full((9, 9), 0.6)
    rgb = np.zeros((9, 9, 3), dtype=np.uint8)
    intrinsics = np.array([[120, 0, 3], [0, 100, 2], [0, 0, 1]])
    mask = np.zeros((9, 9), dtype=bool)
    mask[2:7, 2:9] = True
    guess = estimator.guess_translation(depth, mask, intrinsics)
    np.testing.assert_allclose(guess, [0.01, 0.012, 0.6], atol=1e-8)
    fallback = estimator.register(intrinsics, rgb, depth, np.zeros_like(mask))
    np.testing.assert_array_equal(fallback, np.eye(4))
    assert estimator.pose_last is None
    with np.testing.assert_raises(RuntimeError):
        estimator.track_one(rgb, depth, intrinsics, iteration=2)
    return guess.tolist()


if __name__ == "__main__":
    result = {"cluster_output": check_rotation_candidates(),
              "eroded_outlier_m": check_depth_filter(),
              "projection_guess_m": check_registration_inputs(),
              "empty_registration_leaves_tracking_uninitialized": True}
    print(json.dumps(result))
