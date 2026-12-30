#!/usr/bin/env bash
set -euo pipefail
# 编译官方 SDL 主机模拟器与固件模型测试目标。
rev=$(git -C "$EW_REPO" rev-parse HEAD)
src="$EW_ROOT/cache/P008/$rev"
build="$EW_ROOT/envs/P008/$rev/build"
mkdir -p "$EW_ROOT/cache/P008"
if [[ ! -d "$src/.git" ]]; then
    git clone --no-hardlinks --no-checkout "$EW_REPO" "$src"
    git -C "$src" remote set-url origin "$(git -C "$EW_REPO" remote get-url origin)"
    git -C "$src" checkout --detach "$rev"
fi
cd "$src"
git submodule update --init --checkout --depth=1 -- radio/src/thirdparty/stb
cmake -S . -B "$build" --preset simu -DPCB=X9D -DPCBREV=2019 -DCMAKE_BUILD_TYPE=Release "$@"
cmake --build "$build" --target simu gtests-radio -j4
git submodule status --recursive > "$EW_RUN_DIR/submodules.txt"
