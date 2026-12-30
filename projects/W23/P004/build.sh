#!/usr/bin/env bash
set -euo pipefail
# 采用上游 CI 的 SITL CMake 开关生成可执行文件。
rev=$(git -C "$EW_REPO" rev-parse HEAD)
install="$EW_ROOT/envs/P004/$rev"
src="$EW_ROOT/cache/P004/$rev"
export PATH="$install/bin:$PATH"
cmake -S "$src" -B "$install/build" -DSITL=ON -DCMAKE_POLICY_VERSION_MINIMUM=3.5
cmake --build "$install/build" -j4
sha256sum "$install/build/"*_SITL > "$EW_RUN_DIR/binary.sha256"
