#!/usr/bin/env bash

# 固定源码优先，所有缓存和数据都使用 P107 的工作区。
export PYTHONPATH="$EW_ROOT/cache/P107/audited-source"
export MS_ASSET_DIR="$EW_ROOT/assets/P107/runtime"
export XDG_CACHE_HOME="$EW_ROOT/cache/P107/xdg"
export VK_ICD_FILENAMES=/usr/share/vulkan/icd.d/lvp_icd.x86_64.json
export CUDA_VISIBLE_DEVICES="" LP_NUM_THREADS=4 OMP_NUM_THREADS=2
unset DISPLAY WAYLAND_DISPLAY
mkdir -p "$MS_ASSET_DIR" "$XDG_CACHE_HOME"

p107_python="$EW_ROOT/envs/P107/venv/bin/python"
