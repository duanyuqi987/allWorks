#!/usr/bin/env bash
set -euo pipefail
# 为 ArduCopter 主机 SITL 构建锁定源码，下载必要的 Git 子模块。
rev=$(git -C "$EW_REPO" rev-parse HEAD)
install="$EW_ROOT/envs/P002/$rev"
src="$EW_ROOT/cache/P002/$rev"
uv="$EW_ROOT/envs/tools/uv-0.9.28/bin/uv"
if [[ ! -d "$src/.git" ]]; then
    git clone --no-hardlinks --no-checkout "$EW_REPO" "$src"
    git -C "$src" remote set-url origin "$(git -C "$EW_REPO" remote get-url origin)"
    git -C "$src" checkout --detach "$rev"
fi
"$uv" venv --allow-existing --python /usr/bin/python3 "$install"
UV_CACHE_DIR="$EW_ROOT/cache/uv" "$uv" pip install --python "$install/bin/python" \
    --default-index https://pypi.org/simple pymavlink==2.4.49 empy==3.3.4 \
    dronecan==1.0.27 pexpect==4.9.0 ptyprocess==0.7.0
"$uv" pip check --python "$install/bin/python"
"$uv" pip freeze --python "$install/bin/python" > "$EW_RUN_DIR/python-dependencies.txt"
git -C "$src" submodule update --init --depth=1 --jobs=4 -- \
    modules/waf modules/mavlink modules/gtest modules/littlefs \
    modules/DroneCAN/DSDL modules/DroneCAN/pydronecan \
    modules/DroneCAN/dronecan_dsdlc modules/DroneCAN/libcanard modules/picolibc modules/lwip
git -C "$src/modules/mavlink" submodule update --init --depth=1 -- pymavlink
git -C "$src" submodule status --recursive > "$EW_RUN_DIR/submodules.txt"
