#!/usr/bin/env bash
set -euo pipefail
# 运行独立的 MAVSDK 只读发现用例和无对端边界。
ip link set lo up
rev=$(git -C "$EW_REPO" rev-parse HEAD)
sdk="$EW_ROOT/envs/P011/$rev/bin/python"
cd "$EW_RUN_DIR"
if [[ "${1:-}" == --no-peer ]]; then
    exec "$sdk" "$EW_ROOT/projects/W22/P011/discover.py" --no-peer
fi
source_repo="$EW_ROOT/upstream/W22/P002"
px_rev=$(git -C "$source_repo" rev-parse HEAD)
src="$EW_ROOT/cache/P002/$px_rev"
param="$src/Tools/autotest/default_params/copter.parm"
sha256sum "$param" "$src/build/sitl/bin/arducopter" > inputs.sha256
"$src/build/sitl/bin/arducopter" --model quad --home "0,0,30,0" \
    --defaults "$param" --serial0 udpclient:127.0.0.1:14540 > sitl.log 2>&1 &
sitl=$!
trap 'kill "$sitl" 2>/dev/null || true; wait "$sitl" 2>/dev/null || true' EXIT
"$sdk" "$EW_ROOT/projects/W22/P011/discover.py"
