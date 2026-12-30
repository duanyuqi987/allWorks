#!/usr/bin/env bash
set -euo pipefail
: "${EW_ROOT:?}" "${EW_RUN_DIR:?}"
checked="$EW_ROOT/upstream/W10/P041"
pinned=$(git -C "$checked" rev-parse HEAD)
src="$EW_ROOT/cache/P041/checkout-$pinned"
venv="$EW_ROOT/envs/P041/$pinned"
uv="$EW_ROOT/envs/tools/uv-0.9.28/bin/uv"
wheelhouse="$EW_ROOT/cache/wheels/P043/82e02e8029753ad4ef13cf06be7f4fc5facdda4d"
mkdir -p "$EW_ROOT/cache/P041" "$EW_ROOT/envs/P041"
export UV_CACHE_DIR="$EW_ROOT/cache/P041/uv" UV_NO_PROGRESS=1 GIT_TERMINAL_PROMPT=0
if [[ ! -d "$src/.git" ]]; then
    git clone --shared "$checked" "$src"
    git -C "$src" checkout --detach "$pinned"
fi
[[ $(git -C "$src" rev-parse HEAD) == "$pinned" ]]
git -C "$src" submodule update --init --depth 1 -- dust3r
git -C "$src/dust3r" submodule update --init --depth 1 -- croco
git -C "$src" submodule status --recursive | tee "$EW_RUN_DIR/submodules.txt"
[[ -x "$venv/bin/python" ]] || "$uv" venv --python /usr/bin/python3 "$venv"
"$uv" pip install --python "$venv/bin/python" --default-index https://pypi.org/simple \
    "$wheelhouse"/torch-2.7.1+cpu-*.whl "$wheelhouse"/torchvision-0.22.1+cpu-*.whl \
    numpy==1.26.4 Pillow==11.3.0 huggingface-hub==0.36.0 safetensors==0.6.2 \
    scipy==1.15.3 scikit-learn==1.7.2 einops==0.8.1 opencv-python-headless==4.11.0.86
"$uv" pip check --python "$venv/bin/python"
"$uv" pip freeze --python "$venv/bin/python" > "$EW_RUN_DIR/pip-freeze.txt"
"$venv/bin/python" -c "import sys; sys.path.insert(0, '$src'); import torch; from mast3r.model import AsymmetricMASt3R; import dust3r.inference; print(torch.__version__, torch.cuda.is_available(), AsymmetricMASt3R.__module__)"
