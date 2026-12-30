#!/usr/bin/python3
"""核对原版双目案例输出的米制深度和点云。"""

import json
import sys
from pathlib import Path

import imageio.v3 as iio
import numpy as np
import open3d as o3d


def main():
    """比较有效深度区域和点云的实际点数与 z 坐标。"""
    output = Path(sys.argv[1])
    depth = np.load(output / "depth_meter.npy", allow_pickle=False)
    vis = iio.imread(output / "vis.png")
    cloud = np.asarray(o3d.io.read_point_cloud(str(output / "cloud.ply")).points)
    mask = np.isfinite(depth) & (depth >= 0.1) & (depth <= 10.0)
    valid = depth[mask]
    assert depth.ndim == 2 and vis.shape[:2] == (depth.shape[0], depth.shape[1] * 2)
    assert len(cloud) == len(valid) > 0 and np.isfinite(cloud).all()
    np.testing.assert_allclose(cloud[:, 2], valid, atol=1e-6, rtol=0)
    metrics = {"shape": list(depth.shape), "valid_depth_fraction": float(mask.mean()),
               "points": len(cloud), "median_depth_m": float(np.median(valid)),
               "p05_depth_m": float(np.quantile(valid, 0.05)),
               "p95_depth_m": float(np.quantile(valid, 0.95))}
    if len(sys.argv) > 2:
        prior = np.load(Path(sys.argv[2]) / "depth_meter.npy", allow_pickle=False)
        assert depth.shape == prior.shape
        prior_mask = np.isfinite(prior) & (prior >= 0.1) & (prior <= 10.0)
        np.testing.assert_array_equal(mask, prior_mask)
        np.testing.assert_allclose(valid, prior[prior_mask], atol=1e-4, rtol=0)
        metrics["repeat_max_abs_m"] = float(np.max(np.abs(valid - prior[prior_mask])))
    serialized = json.dumps(metrics, ensure_ascii=False)
    (output / "metrics.json").write_text(serialized + "\n")
    print(serialized)


if __name__ == "__main__":
    main()
