"""在锁定版 CoTracker 官方苹果录像的短片段上执行离线追踪。"""

import json
from itertools import islice
import os
from pathlib import Path
import sys
import time

import imageio.v3 as iio
import numpy as np
import torch
from cotracker.models.core.model_utils import get_points_on_a_grid
from cotracker.predictor import CoTrackerPredictor


def main(source, checkpoint):
    """沿用官方视频张量和离线模型 API，保存网格轨迹与可见性。"""
    output = Path(os.environ["EW_RUN_DIR"])
    torch.set_num_threads(6)
    torch.manual_seed(42)
    source_video = source / "assets/apple.mp4"
    frames = np.stack(list(islice(iio.imiter(source_video, plugin="FFMPEG"), 16)))
    video = torch.from_numpy(frames).permute(0, 3, 1, 2)[None].float()
    model = CoTrackerPredictor(checkpoint=str(checkpoint), offline=True, window_len=60).eval()
    start = time.monotonic()
    with torch.inference_mode():
        tracks, visibility = model(video, grid_size=6)
    grid = get_points_on_a_grid(6, model.interp_shape, device="cpu")
    h, w = video.shape[-2:]
    xy_scale = grid.new_tensor([(w - 1) / (model.interp_shape[1] - 1),
                                (h - 1) / (model.interp_shape[0] - 1)])
    np.savez_compressed(output / "tracks.npz", xy=tracks.numpy(), visible=visibility.numpy(),
                        query_xy=(grid * xy_scale).numpy())
    metrics = {"frames": len(frames), "shape": list(tracks.shape),
               "visibility_shape": list(visibility.shape), "device": str(tracks.device),
               "visible_fraction": float(visibility.float().mean()), "seconds": time.monotonic() - start}
    (output / "metrics.json").write_text(json.dumps(metrics, indent=2) + "\n")
    print(json.dumps(metrics))


if __name__ == "__main__":
    main(Path(sys.argv[1]), Path(sys.argv[2]))
