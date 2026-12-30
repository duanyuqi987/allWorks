#!/usr/bin/env bash
set -euo pipefail
# 链接并运行已固定的 AirLib 原生仿真，与整套上游用例另行记录。
ip link set lo up
cd "$EW_RUN_DIR"
ulimit -c 0
mkdir -p home
export HOME="$PWD/home"
rev=$(git -C "$EW_REPO" rev-parse HEAD)
src="$EW_ROOT/cache/P013/$rev"
lib="$EW_ROOT/envs/P013/$rev/build/output/lib"
g++ -std=c++17 -O1 -pthread \
    -I"$src/AirLib/include" -I"$src/AirLib/deps/eigen3" -I"$src/AirLibUnitTests" \
    -I"$src/MavLinkCom/include" -I"$src/external/rpclib/rpclib-2.3.0/include" \
    "$EW_ROOT/projects/W26/P013/native-probe.cpp" "$lib/libAirLib.a" \
    "$lib/libMavLinkCom.a" "$lib/librpc.a" -o native-probe
sha256sum native-probe "$lib/libAirLib.a" > inputs.sha256
./native-probe "$@"
