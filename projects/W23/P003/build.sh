#!/usr/bin/env bash
set -euo pipefail
# 拉取主机 SITL 相关子模块，构建模拟二进制。
rev=$(git -C "$EW_REPO" rev-parse HEAD)
src="$EW_ROOT/cache/P003/$rev"
if [[ ! -d "$src/.git" ]]; then
    git clone --no-hardlinks --no-checkout "$EW_REPO" "$src"
    git -C "$src" remote set-url origin "$(git -C "$EW_REPO" remote get-url origin)"
    git -C "$src" checkout --detach "$rev"
fi
cd "$src"
git submodule update --init --depth=1 --jobs=3 -- src/config lib/modules/mavlink
make -j4 TARGET=SITL
git submodule status --recursive > "$EW_RUN_DIR/submodules.txt"
sha256sum obj/main/betaflight_SITL.elf > "$EW_RUN_DIR/binary.sha256"
