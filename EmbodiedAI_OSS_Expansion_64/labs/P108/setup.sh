#!/usr/bin/env bash
set -euo pipefail
# 只读复用现有 Python 环境，仿真进程与宿主网络隔离。
prefix=${P108_PYTHON_PREFIX:-/home/ps/anaconda3/envs/lanyue-vla-robocasa}
test -x "$prefix/bin/python"
mkdir -p "$EW_RUN_DIR/cache" "$EW_RUN_DIR/tmp"
export XDG_CACHE_HOME="$EW_RUN_DIR/cache" NUMBA_CACHE_DIR="$EW_RUN_DIR/cache" MPLCONFIGDIR="$EW_RUN_DIR/cache"
export TMPDIR="$EW_RUN_DIR/tmp" MUJOCO_GL=disable CUDA_VISIBLE_DEVICES=
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export PYTHONNOUSERSITE=1 PYTHONDONTWRITEBYTECODE=1
unset PYTHONPATH PYTHONHOME

unshare --user --map-root-user --mount --propagation private --net --kill-child bash -ec '
    prefix=$1
    shift
    mount --bind "$prefix" "$prefix"
    mount -o remount,bind,ro "$prefix"
    findmnt -nro TARGET,FSTYPE,OPTIONS -T "$prefix" > "$EW_RUN_DIR/mounts.txt"
    exec "$prefix/bin/python" -B -s -u "$@"
' bash "$prefix" "$@"
