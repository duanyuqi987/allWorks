#!/usr/bin/env bash
set -euo pipefail
# 将已核验的 wheel 安装进 P099 私有虚拟环境。
base=${P099_BASE_PYTHON_PREFIX:-/home/ps/anaconda3/envs/lanyue-vla-inference}
prefix="$EW_ROOT/envs/P099/venv"
requirements=${1:-"$EW_LAB/runtime-wheels.lock"}
test -x "$base/bin/python"
if [[ ! -x "$prefix/bin/python" ]]; then
    "$base/bin/python" -m venv --system-site-packages "$prefix"
fi
exec unshare --user --map-root-user --mount --propagation private --net --kill-child bash -ec '
    base=$1 prefix=$2 requirements=$3
    mount --bind "$base" "$base"
    mount -o remount,bind,ro "$base"
    exec "$prefix/bin/python" -m pip --isolated install --disable-pip-version-check --no-cache-dir \
        --no-index --only-binary=:all: --no-deps --find-links "$EW_ROOT/assets/P099" \
        -r "$requirements"
' bash "$base" "$prefix" "$requirements"
