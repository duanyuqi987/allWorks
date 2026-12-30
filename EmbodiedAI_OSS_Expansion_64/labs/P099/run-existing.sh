#!/usr/bin/env bash
set -euo pipefail
# 只读探测现有的 Python 3.12 和 PyTorch 前缀，隔离网络及运行缓存。
prefix=${P099_PYTHON_PREFIX:-/home/ps/anaconda3/envs/lanyue-vla-inference}
base=${P099_BASE_PYTHON_PREFIX:-/home/ps/anaconda3/envs/lanyue-vla-inference}
source_dir=${P099_SOURCE_DIR:-}
test -x "$prefix/bin/python"
if [[ -n "$source_dir" ]]; then
    test -r "$source_dir/genesis/__init__.py"
    [[ $(git -C "$source_dir" rev-parse HEAD) == $(git -C "$EW_REPO" rev-parse HEAD) ]]
fi
mkdir -p "$EW_RUN_DIR/cache" "$EW_RUN_DIR/tmp"
export XDG_CACHE_HOME="$EW_RUN_DIR/cache" TMPDIR="$EW_RUN_DIR/tmp"
export NUMBA_CACHE_DIR="$EW_RUN_DIR/cache/numba" MPLCONFIGDIR="$EW_RUN_DIR/cache/matplotlib"
export HF_HOME="$EW_RUN_DIR/cache/huggingface" HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 CUDA_VISIBLE_DEVICES=
export PYTHONNOUSERSITE=1 PYTHONDONTWRITEBYTECODE=1 PYTEST_DISABLE_PLUGIN_AUTOLOAD=1
export PYGLET_HEADLESS=1 MUJOCO_GL=disable
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 QD_NUM_THREADS=2
export QD_OFFLINE_CACHE_FILE_PATH="$EW_RUN_DIR/cache/quadrants"
unset PYTHONPATH PYTHONHOME DISPLAY WAYLAND_DISPLAY
unshare --user --map-root-user --mount --propagation private --net --kill-child bash -ec '
    prefix=$1 base=$2 source_dir=$3
    shift 3
    paths=("$base" "$source_dir")
    [[ "$prefix" == "$base" ]] || paths+=("$prefix")
    for path in "${paths[@]}"; do
        [[ -n "$path" ]] || continue
        mount --bind "$path" "$path"
        mount -o remount,bind,ro "$path"
        findmnt -nro TARGET,FSTYPE,OPTIONS -T "$path"
    done > "$EW_RUN_DIR/mounts.txt"
    if [[ -n "$source_dir" ]]; then
        export PYTHONPATH="$source_dir"
    fi
    exec "$prefix/bin/python" -B -s -u "$@"
' bash "$prefix" "$base" "$source_dir" "$@"
