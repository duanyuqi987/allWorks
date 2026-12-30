"""在独立运行目录执行官方 Depth Anything V2 Small 图像例。"""

import os
from pathlib import Path
import runpy
import sys

import numpy as np
import torch
from depth_anything_v2.dpt import DepthAnythingV2


def main(source, checkpoint):
    """记录官方归一化步骤前的相对深度，同时保存原版可视化。"""
    run = Path(os.environ["EW_RUN_DIR"])
    os.chdir(run)
    (run / "checkpoints").mkdir()
    (run / "checkpoints" / checkpoint.name).symlink_to(checkpoint)
    original = DepthAnythingV2.infer_image

    def capture(model, image, input_size):
        """保存原深度浮点矩阵并将原值交回官方入口。"""
        depth = original(model, image, input_size)
        np.save(run / "depth_relative.npy", depth, allow_pickle=False)
        return depth

    DepthAnythingV2.infer_image = capture
    script = source / "run.py"
    torch.set_num_threads(6)
    sys.argv = [str(script), "--encoder", "vits", "--img-path",
                str(source / "assets/examples/demo01.jpg"), "--outdir", str(run / "prediction"),
                "--pred-only", "--grayscale"]
    try:
        namespace = runpy.run_path(str(script), run_name="__main__")
        print(f"device={namespace['DEVICE']}")
    finally:
        DepthAnythingV2.infer_image = original


if __name__ == "__main__":
    main(Path(sys.argv[1]), Path(sys.argv[2]))
