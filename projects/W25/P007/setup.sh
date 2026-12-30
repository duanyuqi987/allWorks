#!/usr/bin/env bash
set -euo pipefail
# 用发行版 PlatformIO 初始化官方原生测试环境。
rev=$(git -C "$EW_REPO" rev-parse HEAD)
install="$EW_ROOT/envs/P007/$rev"
uv="$EW_ROOT/envs/tools/uv-0.9.28/bin/uv"
src="$EW_ROOT/cache/P007/$rev"
if [[ ! -d "$src/.git" ]]; then
    git clone --no-hardlinks --no-checkout "$EW_REPO" "$src"
    git -C "$src" checkout --detach "$rev"
fi
"$uv" venv --allow-existing --python /usr/bin/python3 "$install"
UV_CACHE_DIR="$EW_ROOT/cache/uv" "$uv" pip install --python "$install/bin/python" \
    --default-index https://pypi.org/simple platformio==6.1.19
"$uv" pip check --python "$install/bin/python"
"$uv" pip freeze --python "$install/bin/python" > "$EW_RUN_DIR/python-dependencies.txt"
export PLATFORMIO_CORE_DIR="$install/core"
export PLATFORMIO_SETTING_ENABLE_TELEMETRY=no
"$install/bin/pio" --version
cd "$src/src"
"$install/bin/pio" pkg install --environment native
