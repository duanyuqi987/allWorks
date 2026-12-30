#!/usr/bin/env bash
set -euo pipefail

lab=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)
root=$(cd -- "$lab/../.." && pwd -P)
environment="$root/envs/P098"
python="$environment/venv312/bin/python"
base_python=${P098_PYTHON:-/home/ps/anaconda3/envs/lanyue-vla-dev/bin/python}
wheelhouse=${P098_WHEELHOUSE:-$environment/wheelhouse312}
if [[ ! -x "$python" ]]; then
    "$base_python" -I -c 'import sys; assert sys.version_info[:2] == (3, 12)'
    "$base_python" -I -m venv "$environment/venv312"
fi

index=(--index-url https://pypi.org/simple)
if [[ -d "$wheelhouse" ]]; then
    index=(--no-index --find-links "$wheelhouse")
fi
"$python" -I -m pip --isolated --disable-pip-version-check install --no-cache-dir \
    --only-binary=:all: --require-hashes "${index[@]}" -r "$lab/requirements.lock"
"$python" -I -m pip check
"$python" -I -c 'import sys, mujoco; from dm_control import suite; from importlib.metadata import version; print(sys.version, sys.executable); print(suite.__file__, version("dm-control"), mujoco.mj_versionString())'
"$python" -I -m pip freeze --all
