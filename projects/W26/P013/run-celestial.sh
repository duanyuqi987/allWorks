#!/usr/bin/env bash
set -euo pipefail
# 独立执行上游天体夹具，可选仅在副本显式传入与输入匹配的日期格式。
mode="${1:?original, explicit-format or full-format required}"
export TZ="${2:?timezone required}" LC_ALL=C
rev=$(git -C "$EW_REPO" rev-parse HEAD)
src="$EW_ROOT/cache/P013/$rev"
cd "$EW_RUN_DIR"
mkdir -p fixture
header="$EW_REPO/AirLibUnitTests/CelestialTests.hpp"
case "$mode" in
    original)
        cp -- "$header" fixture/CelestialTests.hpp
        ;;
    explicit-format|full-format)
        sed 's/Utils::to_time_t("2018-February-22 15:24:00")/Utils::to_time_t("2018-February-22 15:24:00", false, "%Y-%B-%d %H:%M:%S")/' \
            "$header" > fixture/CelestialTests.hpp
        diff -u "$header" fixture/CelestialTests.hpp > fixture.patch || diff_status=$?
        test "${diff_status:-0}" -eq 1
        ;;
    *)
        exit 2
        ;;
esac
printf 'fixture=%s timezone=%s\n' "$mode" "$TZ"
if [[ "$mode" == full-format ]]; then
    cp -- "$EW_REPO/AirLibUnitTests/main.cpp" full-main.cpp
    lib="$EW_ROOT/envs/P013/$rev/build/output/lib"
    g++ -std=c++17 -O1 -include mutex -pthread -I"$PWD/fixture" -I"$src/AirLibUnitTests" \
        -I"$src/AirLib/include" -I"$src/AirLib/deps/eigen3" -I"$src/MavLinkCom/include" \
        -I"$src/external/rpclib/rpclib-2.3.0/include" full-main.cpp \
        "$lib/libAirLib.a" "$lib/libMavLinkCom.a" "$lib/librpc.a" -o celestial-full
    sha256sum full-main.cpp "$header" fixture/CelestialTests.hpp celestial-full > inputs.sha256
    ulimit -c 0
    exec timeout --signal=TERM --kill-after=4s 18s stdbuf -oL -eL ./celestial-full </dev/null
fi
g++ -std=c++17 -O1 -I"$PWD/fixture" -I"$src/AirLibUnitTests" -I"$src/AirLib/include" \
    -I"$src/AirLib/deps/eigen3" "$EW_ROOT/projects/W26/P013/celestial-check.cpp" -o celestial-check
sha256sum "$header" fixture/CelestialTests.hpp celestial-check > inputs.sha256
./celestial-check
