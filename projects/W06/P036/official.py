"""用本地权重执行 Grounding DINO 官方 CPU 图像案例。"""

import argparse
import json
from pathlib import Path
import random
import runpy
import sys
import time

import numpy as np
import torch


def main():
    """向官方入口传入本地语言模型路径并保存上游得到的真实框与短语。"""
    parser = argparse.ArgumentParser()
    parser.add_argument("source", type=Path)
    parser.add_argument("assets", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--box-threshold", type=float, default=0.3)
    args = parser.parse_args()
    args.output.mkdir(exist_ok=True)
    model_dir = args.assets / "bert-base-uncased-86b5e0934494bd15c9632b12f734a8a67f723594"
    if not (model_dir / "model.safetensors").is_file():
        parser.error("local BERT safetensors checkpoint is missing")
    config_source = args.source / "groundingdino/config/GroundingDINO_SwinT_OGC.py"
    config = args.output / "cpu_config.py"
    config.write_text(config_source.read_text() + f"\ntext_encoder_type = {str(model_dir)!r}\n")
    script = args.source / "demo/inference_on_a_image.py"
    random.seed(42)
    np.random.seed(42)
    torch.manual_seed(42)
    torch.set_num_threads(6)
    sys.argv = [str(script), "-c", str(config), "-p", str(args.assets / "groundingdino_swint_ogc.pth"),
                "-i", str(args.source / ".asset/cat_dog.jpeg"), "-o", str(args.output),
                "-t", "cat. dog.", "--cpu-only", "--box_threshold", str(args.box_threshold)]
    start = time.monotonic()
    result = runpy.run_path(str(script), run_name="__main__")
    metrics = {"device": "cpu", "seed": 42, "threshold": args.box_threshold,
               "boxes_cxcywh_normalized": result["boxes_filt"].tolist(),
               "phrases": result["pred_phrases"], "elapsed_s": time.monotonic() - start}
    (args.output / "metrics.json").write_text(json.dumps(metrics, indent=2) + "\n")
    print(json.dumps(metrics, ensure_ascii=False))


if __name__ == "__main__":
    main()
