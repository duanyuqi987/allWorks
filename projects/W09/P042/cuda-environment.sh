#!/usr/bin/env bash

export CUDA_HOME="$EW_ROOT/envs/P042/cuda-12.8.1"
export CUDA_VISIBLE_DEVICES=0 TORCH_CUDA_ARCH_LIST=12.0 MAX_JOBS=4
export WARP_CACHE_PATH="$EW_ROOT/cache/P042/warp"
export TORCH_EXTENSIONS_DIR="$EW_ROOT/cache/P042/torch-extensions"
export CUDA_CACHE_PATH="$EW_ROOT/cache/P042/cuda-jit"
export XDG_CACHE_HOME="$EW_ROOT/cache/P042/xdg"
export MPLBACKEND=Agg MPLCONFIGDIR="$EW_RUN_DIR/matplotlib"
export PATH="$CUDA_HOME/bin:$EW_ROOT/envs/P042/venv/bin:$PATH"

# ATen 引用 cuBLAS、cuSPARSE、cuSOLVER 头文件，接入与 PyTorch 一起安装的发行包。
cuda_headers=$("$EW_ROOT/envs/P042/venv/bin/python" - <<'PY'
from importlib.metadata import distribution
from pathlib import Path

facilities = {"cublas": "cublas_v2.h", "cusparse": "cusparse.h", "cusolver": "cusolverDn.h"}
directories = []
for library, header in facilities.items():
    package = distribution(f"nvidia-{library}-cu12")
    directory = Path(package.locate_file(f"nvidia/{library}/include"))
    if not (directory / header).is_file():
        raise SystemExit(f"{package.metadata['Name']} is missing {header}: {directory}")
    directories.append(str(directory))
print(":".join(directories))
PY
)
export CPATH="$cuda_headers${CPATH:+:$CPATH}"
mkdir -p "$TORCH_EXTENSIONS_DIR" "$CUDA_CACHE_PATH" "$MPLCONFIGDIR"
