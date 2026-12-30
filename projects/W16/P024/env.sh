#!/usr/bin/env bash
set -euo pipefail
uv="$EW_ROOT/envs/tools/uv-0.9.28/bin/uv"
repo="$EW_ROOT/upstream/W16/P024"
sha=$(git -C "$repo" rev-parse HEAD)
envdir="$EW_ROOT/envs/P024/$sha"
export UV_CACHE_DIR="$EW_ROOT/cache/uv"
source_dir="$EW_ROOT/cache/P024/source-$sha"
if [[ ! -d "$source_dir" ]]; then
    mkdir -p "$source_dir"
    git -C "$repo" archive HEAD | tar -x -C "$source_dir"
fi
if [[ ! -x "$envdir/bin/python" ]]; then
    "$uv" venv --python /home/ps/anaconda3/envs/lanyue-vla-dev/bin/python "$envdir"
fi
"$uv" pip install --python "$envdir/bin/python" --default-index https://pypi.org/simple \
    "$EW_ROOT/cache/P024/wheels/jaxlib-0.10.1-cp312-cp312-manylinux_2_27_x86_64.whl" \
    "$EW_ROOT/cache/P024/wheels/pyarrow-27.0.0-cp312-cp312-manylinux_2_28_x86_64.whl" \
    "$EW_ROOT/cache/P024/wheels/warp_lang-1.20.0-py3-none-manylinux_2_28_x86_64.whl" \
    opencv-python==4.10.0.84 -e "$source_dir[test]"
"$uv" pip check --python "$envdir/bin/python"
"$uv" pip freeze --python "$envdir/bin/python" > "$EW_RUN_DIR/pip-freeze.txt"
JAX_PLATFORMS=cpu PYTHONNOUSERSITE=1 "$envdir/bin/python" -c 'import jax, loco_mujoco, mujoco; print(loco_mujoco.__version__, mujoco.__version__, jax.__version__, jax.devices("cpu")); assert "UnitreeH1" in loco_mujoco.get_registered_envs()'
