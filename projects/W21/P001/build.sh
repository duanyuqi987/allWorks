#!/usr/bin/env bash
set -euo pipefail
# 编译官方 SIH 目标，仅取该目标使用的锁定子模块。
rev=$(git -C "$EW_REPO" rev-parse HEAD)
install="$EW_ROOT/envs/P001/$rev"
export PATH="$install/bin:$PATH"
unset LD_LIBRARY_PATH
cd "$EW_ROOT/cache/P001/$rev"
modules=(
    src/drivers/gps/devices
    src/lib/cdrstream/cyclonedds
    src/lib/cdrstream/rosidl
    src/lib/crypto/libtomcrypt
    src/lib/crypto/libtommath
    src/lib/crypto/monocypher
    src/lib/events/libevents
    src/lib/heatshrink/heatshrink
    src/lib/ulog_cpp
    src/modules/mavlink/mavlink
    src/modules/uxrce_dds_client/Micro-XRCE-DDS-Client
    src/modules/uxrce_dds_client/Micro-XRCE-DDS-Client-v3
    src/modules/zenoh/zenoh-pico
)
git submodule update --init --checkout --force --recursive --depth=1 --jobs=4 -- "${modules[@]}"
module_list=$(IFS=';'; printf '%s' "${modules[*]}")
cmake -S . -B build/px4_sitl_sih -G Ninja -DCONFIG=px4_sitl_sih \
    "-DPX4_GIT_SUBMODULES=$module_list" "-DPython3_EXECUTABLE=$install/bin/python" \
    "-DPYTHON_EXECUTABLE=$install/bin/python" "$@"
cmake --build build/px4_sitl_sih -j6
git submodule status --recursive > "$EW_RUN_DIR/submodules.txt"
sha256sum build/px4_sitl_sih/bin/px4 > "$EW_RUN_DIR/binary.sha256"
