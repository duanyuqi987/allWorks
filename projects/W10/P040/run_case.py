"""执行 VGGT 官方快速开始及其 CPU 输入与输出对照。"""

import argparse
import json
import os
from pathlib import Path
import sys
import time

import numpy as np
import torch
from safetensors.torch import load_file


def run_prediction(source, model_path, phase):
    """执行锁定 VGGT 源码，保存深度、相机和世界坐标。"""
    sys.path.insert(0, str(source))
    from vggt.models.vggt import VGGT
    from vggt.utils.load_fn import load_and_preprocess_images

    image_root = source / "examples/kitchen/images"
    images = load_and_preprocess_images([image_root / "00.png", image_root / "01.png"])
    if phase == "contract":
        test_invalid_inputs(load_and_preprocess_images, image_root)
    torch.manual_seed(0)
    torch.set_num_threads(4)
    begin = time.monotonic()
    model = VGGT().eval()
    model.load_state_dict(load_file(str(model_path)), strict=True)
    with torch.inference_mode():
        prediction = model(images)
    return images, prediction, time.monotonic() - begin


def test_invalid_inputs(loader, image_root):
    """断言官方预处理器拒绝无数据及不支持的缩放模式。"""
    for images, mode in [([], "crop"), ([image_root / "00.png"], "fit")]:
        try:
            loader(images, mode=mode)
        except ValueError as error:
            print(f"invalid input rejected: {error}")
        else:
            raise AssertionError(f"{images}, {mode} unexpectedly accepted")


def reprojection_statistics(points, depth, extrinsic, intrinsic):
    """测量模型点图重投影与官方深度反投影的自一致性。"""
    from vggt.utils.geometry import unproject_depth_map_to_point_map

    z_depth, point_map = depth[0].numpy(), points[0].numpy()
    poses, calibration = extrinsic[0].numpy(), intrinsic[0].numpy()
    unprojected = unproject_depth_map_to_point_map(z_depth, poses, calibration)
    height, width = z_depth.shape[1:3]
    grid_x, grid_y = np.meshgrid(np.arange(width), np.arange(height))
    expected_pixels = np.stack((grid_x, grid_y), axis=-1)
    metrics = {}
    for label, xyz in (("point_head", point_map), ("unprojected_depth", unprojected)):
        uvw = np.einsum("shwi,sji->shwj", xyz, poses[:, :, :3]) + poses[:, None, None, :, 3]
        xyz_pixels = np.einsum("shwi,sji->shwj", uvw, calibration)
        valid = xyz_pixels[..., 2] > 1e-6
        pixels = xyz_pixels[valid, :2] / xyz_pixels[valid, 2:3]
        errors = np.linalg.norm(pixels - np.broadcast_to(expected_pixels, xyz_pixels.shape[:-1] + (2,))[valid], axis=-1)
        assert errors.size
        metrics[label] = {"positive_depth_ratio": float(valid.mean()), "median_px": float(np.median(errors)),
                          "p95_px": float(np.percentile(errors, 95))}
    assert metrics["unprojected_depth"]["p95_px"] < 0.01
    return metrics


def evidence(images, prediction, elapsed):
    """检查整条网络的数据约定与数值，然后计算可重跑指标。"""
    from vggt.utils.pose_enc import pose_encoding_to_extri_intri

    count, _, height, width = images.shape
    assert (count, width) == (2, 518)
    extrinsic, intrinsic = pose_encoding_to_extri_intri(prediction["pose_enc"], (height, width))
    depth = prediction["depth"]
    points = prediction["world_points"]
    assert depth.shape == (1, count, height, width, 1)
    assert points.shape == (1, count, height, width, 3)
    assert extrinsic.shape == (1, count, 3, 4)
    assert intrinsic.shape == (1, count, 3, 3)
    assert all(torch.isfinite(x).all() for x in [depth, points, extrinsic, intrinsic])
    assert (depth > 0).all()
    rotation = extrinsic[0, :, :, :3]
    torch.testing.assert_close(
        rotation @ rotation.transpose(-1, -2), torch.eye(3).expand(count, -1, -1), rtol=1e-4, atol=1e-4
    )
    result = {
        "device": "cpu", "threads": 4, "elapsed_seconds": round(elapsed, 3),
        "input_shape": list(images.shape), "depth_shape": list(depth.shape),
        "point_shape": list(points.shape), "depth_range": [depth.min().item(), depth.max().item()],
        "focal_px": intrinsic[0, :, 0, 0].tolist(), "seed": 0,
        "reprojection": reprojection_statistics(points, depth, extrinsic, intrinsic),
    }
    return result, {"depth": depth, "points": points, "intrinsic": intrinsic, "extrinsic": extrinsic}


def main():
    """写入数字指标及相机深度结果。"""
    parser = argparse.ArgumentParser()
    parser.add_argument("phase", choices=["official", "contract"])
    args = parser.parse_args()
    root = Path(os.environ["EW_ROOT"])
    output = Path(os.environ["EW_RUN_DIR"])
    model = root / "assets/P040/model.safetensors"
    images, prediction, elapsed = run_prediction(root / "upstream/W10/P040", model, args.phase)
    metrics, tensors = evidence(images, prediction, elapsed)
    np.savez_compressed(output / "prediction.npz", **{name: tensor.numpy() for name, tensor in tensors.items()})
    report = json.dumps(metrics, indent=2)
    (output / "metrics.json").write_text(report + "\n")
    print(report)


if __name__ == "__main__":
    main()
