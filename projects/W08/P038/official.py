"""执行 Apple Depth Pro 官方 CPU CLI 例程并输出原生米制结果。"""

import os
from pathlib import Path
import sys

import torch
from depth_pro.cli import run


def main(source, checkpoint):
    """为 CPU 选择 float32，其余加载、焦距和米制深度逻辑沿用官方实现。"""
    output = Path(os.environ["EW_RUN_DIR"])
    os.chdir(output)
    (output / "checkpoints").mkdir()
    (output / "checkpoints/depth_pro.pt").symlink_to(checkpoint)
    factory = run.create_model_and_transforms

    def cpu_float32(*args, **kwargs):
        """在 CPU 路径中将官方的默认半精度改为 float32。"""
        return factory(*args, **dict(kwargs, precision=torch.float32))

    run.create_model_and_transforms = cpu_float32
    torch.set_num_threads(10)
    sys.argv = ["depth-pro-run", "-i", str(source / "data/example.jpg"),
                "-o", str(output / "predictions"), "--skip-display", "-v"]
    try:
        run.main()
    finally:
        run.create_model_and_transforms = factory


if __name__ == "__main__":
    main(Path(sys.argv[1]), Path(sys.argv[2]))
