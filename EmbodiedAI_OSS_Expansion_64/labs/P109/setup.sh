#!/usr/bin/env bash
set -euo pipefail
# 只读复用已有依赖和源码。RoboCasa 生成的 MJCF 进入当前运行专用覆盖层。
prefix=${P109_PYTHON_PREFIX:-/home/ps/anaconda3/envs/lanyue-vla-robocasa}
assets="$prefix/src/robocasa/robocasa/models/assets"
test -x "$prefix/bin/python" && test -d "$assets/objects"
mkdir -p "$EW_RUN_DIR/cache" "$EW_RUN_DIR/tmp" "$EW_RUN_DIR/overlay"/{lower,upper,work}
export XDG_CACHE_HOME="$EW_RUN_DIR/cache" NUMBA_CACHE_DIR="$EW_RUN_DIR/cache" MPLCONFIGDIR="$EW_RUN_DIR/cache"
export TMPDIR="$EW_RUN_DIR/tmp" MUJOCO_GL=disable CUDA_VISIBLE_DEVICES=
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export PYTHONNOUSERSITE=1 PYTHONDONTWRITEBYTECODE=1 GIT_OPTIONAL_LOCKS=0
unset PYTHONPATH PYTHONHOME

unshare --user --map-root-user --mount --propagation private --net --kill-child bash -ec '
    prefix=$1 assets=$2
    shift 2
    mount --bind "$prefix" "$prefix"
    mount -o remount,bind,ro "$prefix"
    overlay="$EW_RUN_DIR/overlay"
    mount --bind "$assets" "$overlay/lower"
    mount -o remount,bind,ro "$overlay/lower"
    mount -t overlay -o "lowerdir=$overlay/lower,upperdir=$overlay/upper,workdir=$overlay/work,userxattr" overlay "$assets"
    for target in "$prefix" "$overlay/lower" "$assets"; do
        findmnt -nro TARGET,FSTYPE,OPTIONS -T "$target"
    done > "$EW_RUN_DIR/mounts.txt"
    exec "$prefix/bin/python" -B -s -u "$@"
' bash "$prefix" "$assets" "$@"
