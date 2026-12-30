#!/usr/bin/env bash
set -euo pipefail
: "${EW_ROOT:?}" "${EW_RUN_DIR:?}"
source_dir="$EW_ROOT/upstream/W10/P040"
pinned=$(git -C "$source_dir" rev-parse HEAD)
venv="$EW_ROOT/envs/P040/$pinned"
uv="$EW_ROOT/envs/tools/uv-0.9.28/bin/uv"
wheelhouse="$EW_ROOT/cache/wheels/P043/82e02e8029753ad4ef13cf06be7f4fc5facdda4d"
mkdir -p "$EW_ROOT/cache/P040" "$EW_ROOT/envs/P040"
export UV_CACHE_DIR="$EW_ROOT/cache/P040/uv" UV_NO_PROGRESS=1
[[ -x "$venv/bin/python" ]] || "$uv" venv --python /usr/bin/python3 "$venv"
"$uv" pip install --python "$venv/bin/python" --default-index https://pypi.org/simple \
    "$wheelhouse"/torch-2.7.1+cpu-*.whl "$wheelhouse"/torchvision-0.22.1+cpu-*.whl \
    numpy==1.26.4 Pillow==11.3.0 huggingface-hub==0.36.0 einops==0.8.1 safetensors==0.6.2
"$uv" pip check --python "$venv/bin/python"
"$uv" pip freeze --python "$venv/bin/python" > "$EW_RUN_DIR/pip-freeze.txt"
"$venv/bin/python" -c "import sys; sys.path.insert(0, '$source_dir'); import torch; from vggt.models.vggt import VGGT; print(torch.__version__, torch.cuda.is_available(), VGGT.__module__)"
