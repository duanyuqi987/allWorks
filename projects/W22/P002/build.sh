#!/usr/bin/env bash
set -euo pipefail
# 编译同一提交的 ArduCopter SITL。
rev=$(git -C "$EW_REPO" rev-parse HEAD)
install="$EW_ROOT/envs/P002/$rev"
export PATH="$install/bin:$PATH"
cd "$EW_ROOT/cache/P002/$rev"
python3 waf configure --board sitl --no-submodule-update "$@"
python3 waf copter -j6
sha256sum build/sitl/bin/arducopter > "$EW_RUN_DIR/binary.sha256"
