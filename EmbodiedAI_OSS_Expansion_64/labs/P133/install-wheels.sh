#!/usr/bin/env bash
set -euo pipefail
# 在 P133 单独前缀中离线安装经过锁定的依赖。
base=${P133_PYTHON_BASE:-/home/ps/anaconda3/envs/lanyue-vla-dev}
target="$EW_ROOT/envs/P133/venv"
if [[ ! -x "$target/bin/python" ]]; then
    "$base/bin/python" -m venv "$target"
fi
exec unshare --user --map-root-user --mount --propagation private --net --kill-child bash -ec '
    base=$1 target=$2
    mount --bind "$base" "$base"
    mount -o remount,bind,ro "$base"
    exec "$target/bin/python" -m pip --isolated install --disable-pip-version-check --require-hashes \
        --only-binary=:all: --no-index --no-deps --find-links "$EW_ROOT/assets/P133" \
        --find-links "$EW_ROOT/assets/P132" --find-links "$EW_ROOT/assets/P099" -r "$EW_LAB/wheels.lock"
' bash "$base" "$target"
