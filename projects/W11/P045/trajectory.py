"""关联 TUM 相机和深度时间戳，计算绝对与相对轨迹误差。"""

import argparse
from bisect import bisect_left, bisect_right
from pathlib import Path
import json

import numpy as np
from scipy.spatial.transform import Rotation


def read_rows(path):
    """用带时间戳的首列索引官方 TUM 文本。"""
    pairs = {}
    for line in path.read_text().splitlines():
        text = line.split("#", 1)[0].strip()
        if text:
            stamp, *value = text.replace(",", " ").split()
            pairs[float(stamp)] = value
    return pairs


def associate(first, second, radius=0.02):
    """对距离在 20 ms 内的候选按时间差排序，执行一对一配对。"""
    times = sorted(second)
    candidates = [
        (abs(a - b), a, b)
        for a in first
        for b in times[bisect_left(times, a - radius):bisect_right(times, a + radius)]
    ]
    matched = []
    used_first, used_second = set(), set()
    for _, left, right in sorted(candidates):
        if left not in used_first and right not in used_second:
            matched.append((left, right))
            used_first.add(left)
            used_second.add(right)
    return sorted(matched)


def write_image_pairs(dataset, target):
    """生成 rgbd_tum 支持的四列表和关联统计。"""
    rgb, depth = (read_rows(dataset / name) for name in ("rgb.txt", "depth.txt"))
    matches = associate(rgb, depth)
    assert len(matches) >= 100
    text = "".join(f"{a:.9f} {rgb[a][0]} {b:.9f} {depth[b][0]}\n" for a, b in matches)
    target.write_text(text)
    return len(matches)


def rigid_alignment(estimated, reference):
    """使用 SVD 计算无尺度调整的刚体配准。"""
    x_center, y_center = estimated.mean(axis=0), reference.mean(axis=0)
    centered_x, centered_y = estimated - x_center, reference - y_center
    u, _, vh = np.linalg.svd(centered_x.T @ centered_y)
    sign = np.linalg.det(u @ vh)
    matrix = u @ np.diag([1, 1, sign]) @ vh
    return centered_x @ matrix + y_center


def relative_displacement(poses, starts, ends):
    """返回两帧相对位姿的平移，以各自起始相机坐标为参考。"""
    origins = poses[starts]
    shifts = poses[ends, :3] - origins[:, :3]
    return Rotation.from_quat(origins[:, 3:7]).inv().apply(shifts)


def one_second_matches(times):
    """选取约一秒间隔的有效成对相机时刻。"""
    requested = times + 1.0
    ends = np.searchsorted(times, requested)
    valid = np.flatnonzero(ends < len(times))
    close = (times[ends[valid]] - requested[valid]) <= 0.06
    return valid[close], ends[valid[close]]


def evaluate(ground_truth, estimate, rgb_depth_pairs):
    """保留匹配规模、覆盖率、无尺度 ATE 与 1 秒平移 RPE。"""
    actual, predicted = read_rows(ground_truth), read_rows(estimate)
    times = associate(predicted, actual)
    assert len(times) >= 100 and len(predicted) / rgb_depth_pairs >= 0.75
    estimate_arr = np.array([predicted[a][:7] for a, _ in times], dtype=np.float64)
    ref_arr = np.array([actual[b][:7] for _, b in times], dtype=np.float64)
    assert np.isfinite(estimate_arr).all() and np.isfinite(ref_arr).all()
    alignment = rigid_alignment(estimate_arr[:, :3], ref_arr[:, :3])
    ate = np.linalg.norm(alignment - ref_arr[:, :3], axis=1)
    frame_times = np.array([a for a, _ in times])
    first, last = one_second_matches(frame_times)
    assert len(first) >= 100
    delta_error = relative_displacement(estimate_arr, first, last) - relative_displacement(ref_arr, first, last)
    return {
        "rgb_depth_pairs": rgb_depth_pairs, "estimated_frames": len(predicted), "gt_pairs": len(times),
        "coverage": len(predicted) / rgb_depth_pairs, "rpe_1s_pairs": len(first),
        "ate_rmse_m": float(np.sqrt(np.mean(ate ** 2))), "ate_median_m": float(np.median(ate)),
        "rpe_1s_translation_rmse_m": float(np.sqrt(np.mean(np.sum(delta_error**2, axis=1)))),
    }


def unit_checks():
    """验证缺失可用时刻及已知刚体变换能被正确处理。"""
    assert associate({0.0: []}, {0.1: []}) == []
    assert associate({0.0: [], 0.01: []}, {0.01: []}) == [(0.01, 0.01)]
    cloud = np.array([[0, 0, 0], [1, 1, 0], [1, 0, 1], [1, 1, 1]], dtype=float)
    moved = Rotation.from_euler("Z", 33, degrees=True).apply(cloud) + [1, 2, 3]
    np.testing.assert_allclose(rigid_alignment(cloud, moved), moved, rtol=0, atol=1e-12)


def main():
    """按复跑阶段生成输入关联或实测指标。"""
    parser = argparse.ArgumentParser()
    parser.add_argument("stage", choices=["prepare", "evaluate", "self-test"])
    parser.add_argument("dataset", type=Path, nargs="?")
    parser.add_argument("run", type=Path, nargs="?")
    opts = parser.parse_args()
    if opts.stage == "self-test":
        unit_checks()
        print("timestamp association and rigid alignment passed")
    elif opts.stage == "prepare":
        print(write_image_pairs(opts.dataset, opts.run / "association.txt"))
    else:
        unit_checks()
        frame_count = len((opts.run / "association.txt").read_text().splitlines())
        result = evaluate(opts.dataset / "groundtruth.txt", opts.run / "CameraTrajectory.txt", frame_count)
        report = json.dumps(result, indent=2)
        (opts.run / "metrics.json").write_text(report + "\n")
        print(report)


if __name__ == "__main__":
    main()
