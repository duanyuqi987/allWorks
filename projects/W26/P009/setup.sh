#!/usr/bin/env bash
set -euo pipefail
# 编译 OpenHD 上游 portable ground 端和 CPU 回环测试。
rev=$(git -C "$EW_REPO" rev-parse HEAD)
src="$EW_ROOT/cache/P009/$rev"
out="$EW_ROOT/envs/P009/$rev"
mkdir -p "$EW_ROOT/cache/P009" "$out"
if [[ ! -d "$src/.git" ]]; then
    git clone --no-hardlinks --no-checkout "$EW_REPO" "$src"
    git -C "$src" remote set-url origin "$(git -C "$EW_REPO" remote get-url origin)"
    git -C "$src" checkout --detach "$rev"
fi
cd "$src"
git submodule update --init --checkout --depth=1 --jobs=4 -- \
    OpenHD/ohd_common/lib/json OpenHD/ohd_common/lib/spdlog \
    OpenHD/ohd_interface/lib/devourer OpenHD/ohd_interface/lib/wifibroadcast
git submodule status --recursive > "$EW_RUN_DIR/submodules.txt"
cmake -S OpenHD -B "$out/build" -DOPENHD_PORTABLE_GROUND=ON -DCMAKE_BUILD_TYPE=Release "$@"
cmake --build "$out/build" --target openhd_ground test_ground_udp test_ground_rx_worker -j4
find "$out/build" -type f -name openhd_ground -exec sha256sum {} + > "$EW_RUN_DIR/binary.sha256"
test -s "$EW_RUN_DIR/binary.sha256"
