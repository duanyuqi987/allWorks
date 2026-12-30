#!/usr/bin/env bash
set -euo pipefail
relative=python/py_package/example/offscreen.py
example="$EW_ROOT/cache/P106/audited-source/$relative"
python="$EW_ROOT/envs/P106/venv/bin/python"

# 用固定 Git 树验证原示例，输出只写本次记录目录。
[[ "$(git hash-object -- "$example")" == "$(git -C "$EW_REPO" rev-parse "HEAD:$relative")" ]]
export VK_ICD_FILENAMES="${VK_ICD_FILENAMES:-/usr/share/vulkan/icd.d/lvp_icd.x86_64.json}"
export XDG_CACHE_HOME="$EW_ROOT/cache/P106/xdg"
export CUDA_VISIBLE_DEVICES="" LP_NUM_THREADS=4
unset DISPLAY WAYLAND_DISPLAY
cd "$EW_RUN_DIR"
"$python" "$example"
"$python" - <<'PY'
import json
from pathlib import Path

import numpy as np
from PIL import Image

rgb = np.asarray(Image.open("sapien_offscreen.png"))
red_pixels = int(np.count_nonzero((rgb[..., 0].astype(np.int16) - rgb[..., 1]) > 40))
assert rgb.shape == (128, 128, 3) and red_pixels > 100
data = json.dumps({"image_shape": list(rgb.shape), "red_box_pixels": red_pixels})
Path("metrics.json").write_text(data + "\n", encoding="utf-8")
print(data)
PY
