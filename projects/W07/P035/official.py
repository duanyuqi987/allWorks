"""以 SAM2.1 Tiny 和本地权重复跑 Grounded SAM 2 官方图像例。"""

import os
from pathlib import Path
import re
import runpy
import sys

import torch


def arguments(source, assets, run):
    """生成指向已核对本地权重的配置，并保留原例程输入图与提示。"""
    dino = assets / "P036"
    bert = dino / "bert-base-uncased-86b5e0934494bd15c9632b12f734a8a67f723594"
    config_source = source / "grounding_dino/groundingdino/config/GroundingDINO_SwinT_OGC.py"
    config = run / "cpu_gdino.py"
    config.write_text(config_source.read_text() + f"\ntext_encoder_type = {str(bert)!r}\n")
    return {
        "IMG_PATH": str(source / "notebooks/images/truck.jpg"),
        "SAM2_CHECKPOINT": str(assets / "P035/sam2.1_hiera_tiny.pt"),
        "SAM2_MODEL_CONFIG": "configs/sam2.1/sam2.1_hiera_t.yaml",
        "GROUNDING_DINO_CONFIG": str(config),
        "GROUNDING_DINO_CHECKPOINT": str(dino / "groundingdino_swint_ogc.pth"),
    }


def main(source, assets):
    """只修改样例的运行配置，后续框提示、掩膜和 RLE 走原版代码。"""
    run = Path(os.environ["EW_RUN_DIR"])
    script = source / "grounded_sam2_local_demo.py"
    text = script.read_text()
    for name, value in arguments(source, assets, run).items():
        text, count = re.subn(rf"^{name} = .*$", lambda _: f"{name} = {value!r}", text, flags=re.M)
        if count != 1:
            raise ValueError(f"cannot uniquely locate example setting: {name}")
    adapted = run / script.name
    adapted.write_text(text)
    os.chdir(run)
    torch.set_num_threads(6)
    torch.manual_seed(42)
    runpy.run_path(str(adapted), run_name="__main__")


if __name__ == "__main__":
    main(Path(sys.argv[1]), Path(sys.argv[2]))
