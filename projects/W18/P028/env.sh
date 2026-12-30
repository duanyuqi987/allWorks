#!/usr/bin/env bash
set -euo pipefail
uv="$EW_ROOT/envs/tools/uv-0.9.28/bin/uv"
envdir="$EW_ROOT/envs/P028/cpu-contract"
export UV_CACHE_DIR="$EW_ROOT/cache/uv"
if [[ ! -x "$envdir/bin/python" ]]; then
    "$uv" venv --python /usr/bin/python3 "$envdir"
fi
"$uv" pip install --python "$envdir/bin/python" --default-index https://pypi.org/simple \
    --index https://download.pytorch.org/whl/cpu torch==2.3.1+cpu
"$uv" pip install --python "$envdir/bin/python" --default-index https://pypi.org/simple \
    numpy==1.26.4 PyYAML==6.0.2 hydra-core==1.3.2
"$uv" pip check --python "$envdir/bin/python"
"$uv" pip freeze --python "$envdir/bin/python" > "$EW_RUN_DIR/pip-freeze.txt"
"$envdir/bin/python" -c 'import importlib.util, torch; print(torch.__version__); print("isaacgym_available",bool(importlib.util.find_spec("isaacgym")))'
