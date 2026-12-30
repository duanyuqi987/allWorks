#!/usr/bin/env bash
set -euo pipefail
uv="$EW_ROOT/envs/tools/uv-0.9.28/bin/uv"
repo="$EW_ROOT/upstream/W17/P025"
rev=$(git -C "$repo" rev-parse HEAD)
envdir="$EW_ROOT/envs/P025/$rev"
source_dir="$EW_ROOT/cache/P025/source-$rev"
export UV_CACHE_DIR="$EW_ROOT/cache/uv"
if [[ ! -d "$source_dir" ]]; then
    mkdir -p "$source_dir"
    git -C "$repo" archive HEAD | tar -x -C "$source_dir"
    sed -i 's|smplx @ git+https://github.com/vchoutas/smplx"|smplx @ git+https://github.com/vchoutas/smplx@1265df7ba545e8b00f72e7c557c766e15c71632f"|' "$source_dir/pyproject.toml"
fi
if [[ ! -x "$envdir/bin/python" ]]; then
    "$uv" venv --python /usr/bin/python3 "$envdir"
fi
"$uv" pip install --python "$envdir/bin/python" --default-index https://pypi.org/simple \
    --index https://download.pytorch.org/whl/cpu torch==2.3.1+cpu
"$uv" pip install --python "$envdir/bin/python" --default-index https://pypi.org/simple \
    torch==2.3.1+cpu numpy==1.26.4 opencv-python==4.10.0.84 \
    mink==1.3.0 mujoco==3.13.0 qpsolvers==4.13.0 proxsuite==0.7.3 pytest==9.0.3 -e "$source_dir"
"$uv" pip check --python "$envdir/bin/python"
"$uv" pip freeze --python "$envdir/bin/python" > "$EW_RUN_DIR/pip-freeze.txt"
"$envdir/bin/python" -c 'import general_motion_retargeting,mujoco,torch; print(general_motion_retargeting.__file__,mujoco.__version__,torch.__version__)'
