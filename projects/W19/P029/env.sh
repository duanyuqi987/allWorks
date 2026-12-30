#!/usr/bin/env bash
set -euo pipefail
uv="$EW_ROOT/envs/tools/uv-0.9.28/bin/uv"
envdir="$EW_ROOT/envs/P029/sim2sim-cpu"
export UV_CACHE_DIR="$EW_ROOT/cache/uv"
if [[ ! -x "$envdir/bin/python" ]]; then
    "$uv" venv --python /usr/bin/python3 "$envdir"
fi
"$uv" pip install --python "$envdir/bin/python" --default-index https://pypi.org/simple \
    --index https://download.pytorch.org/whl/cpu torch==2.3.1+cpu
"$uv" pip install --python "$envdir/bin/python" --default-index https://pypi.org/simple \
    mujoco==3.1.6 numpy==1.26.4 \
    scipy==1.15.3 PyYAML==6.0.2 joblib==1.4.2 easydict==1.13 tqdm==4.67.1 \
    smplx==0.1.28 tensorboard==2.19.0 imageio==2.37.0
"$uv" pip check --python "$envdir/bin/python"
"$uv" pip freeze --python "$envdir/bin/python" > "$EW_RUN_DIR/pip-freeze.txt"
"$envdir/bin/python" -c 'import mujoco, torch; print(torch.__version__, mujoco.__version__); assert not torch.cuda.is_available()'
