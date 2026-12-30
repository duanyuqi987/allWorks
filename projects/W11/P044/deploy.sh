#!/usr/bin/env bash
set -euo pipefail
: "${EW_ROOT:?}" "${EW_RUN_DIR:?}"
repo="$EW_ROOT/upstream/W11/P044"
sha=$(git -C "$repo" rev-parse HEAD)
venv="$EW_ROOT/envs/P044/$sha"
uv="$EW_ROOT/envs/tools/uv-0.9.28/bin/uv"
wheelhouse="$EW_ROOT/cache/wheels/P043/82e02e8029753ad4ef13cf06be7f4fc5facdda4d"
mkdir -p "$EW_ROOT/cache/P044" "$EW_ROOT/envs/P044"
export UV_CACHE_DIR="$EW_ROOT/cache/P044/uv" UV_NO_PROGRESS=1
[[ -x "$venv/bin/python" ]] || "$uv" venv --python /usr/bin/python3 "$venv"
"$uv" pip install --python "$venv/bin/python" --default-index https://pypi.org/simple \
    "$wheelhouse"/torch-2.7.1+cpu-*.whl "$wheelhouse"/torchvision-0.22.1+cpu-*.whl \
    numpy==1.26.4 ftfy==6.3.1 regex==2025.9.18 ruff==0.12.8 \
    torchmetrics==1.8.2 termcolor==3.2.0 omegaconf==2.3.0
"$uv" pip check --python "$venv/bin/python"
"$uv" pip freeze --python "$venv/bin/python" > "$EW_RUN_DIR/pip-freeze.txt"
"$venv/bin/python" -c "import sys; sys.path.insert(0, '$repo'); from hubconf import dinov3_vits16; print(dinov3_vits16.__module__)"
