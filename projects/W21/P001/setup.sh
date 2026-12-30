#!/usr/bin/env bash
set -euo pipefail
# 为锁定 PX4 提交准备隔离工具链和可构建源码副本。
rev=$(git -C "$EW_REPO" rev-parse HEAD)
install="$EW_ROOT/envs/P001/$rev"
src="$EW_ROOT/cache/P001/$rev"
uv="$EW_ROOT/envs/tools/uv-0.9.28/bin/uv"
if [[ ! -d "$src/.git" ]]; then
    git clone --no-hardlinks --no-checkout "$EW_REPO" "$src"
    git -C "$src" remote set-url origin "$(git -C "$EW_REPO" remote get-url origin)"
    git -C "$src" checkout --detach "$rev"
fi
"$uv" venv --allow-existing --python /usr/bin/python3 "$install"
UV_CACHE_DIR="$EW_ROOT/cache/uv" "$uv" pip install --python "$install/bin/python" \
    --default-index https://pypi.org/simple -r "$src/Tools/setup/requirements.txt" ninja==1.13.0
"$uv" pip check --python "$install/bin/python"
"$uv" pip freeze --python "$install/bin/python" > "$EW_RUN_DIR/python-dependencies.txt"
"$install/bin/python" --version
g++ --version | head -1
cmake --version | head -1
