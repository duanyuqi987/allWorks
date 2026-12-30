"""执行 MASt3R README 的 Chateau 双帧互近邻案例。"""

import argparse
import json
import os
from pathlib import Path
import sys
import time

import cv2
import numpy as np
import torch


def input_images(source):
    """复用 DUSt3R 的官方预处理及 CroCo 固定样例。"""
    import mast3r.utils.path_to_dust3r  # noqa: F401
    from dust3r.utils.image import load_images

    fixture = source / "dust3r/croco/assets"
    return load_images([str(fixture / name) for name in ("Chateau1.png", "Chateau2.png")], size=512)


def verify_distance(matcher, extract_neighbors):
    """验证单一对应关系和拒绝未知距离的边界。"""
    descriptors = torch.eye(16).reshape(4, 4, 16)
    xy1, xy2 = matcher(descriptors, descriptors, subsample_or_initxy1=1, device="cpu", dist="dot")
    np.testing.assert_array_equal(xy1, xy2)
    assert len(xy1) == 16
    try:
        extract_neighbors(descriptors.reshape(16, 16), descriptors.reshape(16, 16), device="cpu", dist="unknown")
    except ValueError as error:
        print(f"unsupported distance rejected: {error}")
    else:
        raise AssertionError("unsupported distance accepted")


def match_descriptors(result, matcher):
    """执行上游双向匹配及 3 像素边界裁剪。"""
    desc1, desc2 = (result[side]["desc"][0].detach() for side in ("pred1", "pred2"))
    options = dict(subsample_or_initxy1=8, device="cpu", dist="dot", block_size=2048)
    xy1, xy2 = matcher(desc1, desc2, **options)
    valid = (xy1 >= 3).all(1) & (xy2 >= 3).all(1)
    valid &= (xy1 < np.array(desc1.shape[:2][::-1]) - 3).all(1)
    valid &= (xy2 < np.array(desc2.shape[:2][::-1]) - 3).all(1)
    assert len(xy1) >= valid.sum() > 0
    return xy1[valid], xy2[valid], [list(desc1.shape), list(desc2.shape)]


def compare_epipolar(first, second):
    """用相同 RANSAC 约束报告每种对应关系的内点比例和几何距离。"""
    matrix, mask = cv2.findFundamentalMat(first, second, cv2.FM_RANSAC, 1.5, 0.99)
    assert matrix is not None and mask is not None and len(mask) == len(first)
    good = mask.ravel().astype(bool)
    assert good.sum() >= 8
    p1 = np.column_stack((first[good], np.ones(good.sum())))
    p2 = np.column_stack((second[good], np.ones(good.sum())))
    r_lines = p1 @ matrix.T
    l_lines = p2 @ matrix
    lines_l2 = (r_lines[:, :2]**2 + l_lines[:, :2]**2).sum(axis=1)
    epipolar_px = np.abs(np.sum(p2 * r_lines, axis=1)) / np.sqrt(np.maximum(lines_l2, 1e-12))
    return {"matches": len(first), "inliers": int(good.sum()), "inlier_ratio": float(good.mean()),
            "median_sampson_px": float(np.median(epipolar_px))}


def evaluate_orb(result):
    """对同一预处理图像跑经典 ORB 互配和 RANSAC 基准。"""
    images = []
    for view in (result["view1"], result["view2"]):
        rgb = ((view["img"][0].permute(1, 2, 0).numpy() * 0.5 + 0.5) * 255).clip(0, 255)
        images.append(cv2.cvtColor(rgb.astype(np.uint8), cv2.COLOR_RGB2GRAY))
    start = time.monotonic()
    detector = cv2.ORB_create(nfeatures=1500)
    (key1, desc1), (key2, desc2) = [detector.detectAndCompute(image, None) for image in images]
    assert desc1 is not None and desc2 is not None
    pairs = sorted(cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True).match(desc1, desc2),
                   key=lambda hit: hit.distance)
    xy1 = np.float64([key1[hit.queryIdx].pt for hit in pairs])
    xy2 = np.float64([key2[hit.trainIdx].pt for hit in pairs])
    matching_seconds = round(time.monotonic() - start, 3)
    return {**compare_epipolar(xy1, xy2), "feature_and_matching_seconds": matching_seconds}


def main():
    """写入完整互近邻对应和运行结果。"""
    parser = argparse.ArgumentParser()
    parser.add_argument("phase", choices=["official", "contract"])
    args = parser.parse_args()
    source = Path(os.environ["EW_MAST3R_SOURCE"])
    root = Path(os.environ["EW_ROOT"])
    run = Path(os.environ["EW_RUN_DIR"])
    sys.path.insert(0, str(source))
    from mast3r.fast_nn import bruteforce_reciprocal_nns, fast_reciprocal_NNs
    from mast3r.model import AsymmetricMASt3R
    from dust3r.inference import inference

    torch.set_num_threads(4)
    torch.manual_seed(0)
    cv2.setNumThreads(4)
    cv2.setRNGSeed(0)
    if args.phase == "contract":
        verify_distance(fast_reciprocal_NNs, bruteforce_reciprocal_nns)
    start = time.monotonic()
    model = AsymmetricMASt3R.from_pretrained(str(root / "assets/P041"), strict=True).eval()
    setup_seconds = round(time.monotonic() - start, 3)
    inputs = [tuple(input_images(source))]
    start = time.monotonic()
    result = inference(inputs, model, "cpu", batch_size=1, verbose=False)
    xy1, xy2, shape = match_descriptors(result, fast_reciprocal_NNs)
    inference_seconds = round(time.monotonic() - start, 3)
    geometry = {"mast3r": compare_epipolar(xy1, xy2), "orb": evaluate_orb(result)}
    np.savez_compressed(run / "matches.npz", chateau1_xy=xy1, chateau2_xy=xy2)
    output = json.dumps({"device": "cpu", "seed": 0, "threads": 4, "descriptor_shapes": shape,
                         "matches_after_border_filter": len(xy1),
                         "model_load_seconds": setup_seconds,
                         "inference_and_matching_seconds": inference_seconds,
                         "epipolar_geometry": geometry}, indent=2)
    (run / "metrics.json").write_text(output + "\n")
    print(output)


if __name__ == "__main__":
    main()
