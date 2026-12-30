#!/usr/bin/env bash
set -euo pipefail
# 从原版 ArduCopter 进程采集回环遥测，按用例选择仿真 GPS 配置。
ip link set lo up
rev=$(git -C "$EW_REPO" rev-parse HEAD)
src="$EW_ROOT/cache/P002/$rev"
install="$EW_ROOT/envs/P002/$rev"
cd "$EW_RUN_DIR"
param="$src/Tools/autotest/default_params/copter.parm"
if [[ "${1:-}" == --gps-disabled ]]; then
    printf 'SIM_GPS1_ENABLE 0\nSIM_GPS2_ENABLE 0\n' > no-gps.parm
    param="$param,$PWD/no-gps.parm"
fi
sha256sum "${param%%,*}" "$src/build/sitl/bin/arducopter" > inputs.sha256
"$src/build/sitl/bin/arducopter" --model quad --home "0,0,30,0" \
    --defaults "$param" --serial0 udpclient:127.0.0.1:14550 > sitl.log 2>&1 &
sitl=$!
trap 'kill "$sitl" 2>/dev/null || true; wait "$sitl" 2>/dev/null || true' EXIT
"$install/bin/python" "$EW_ROOT/projects/W22/P002/telemetry.py" "$@"
