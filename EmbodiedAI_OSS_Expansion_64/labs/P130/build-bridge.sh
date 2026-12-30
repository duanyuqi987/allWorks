#!/usr/bin/env bash
set -euo pipefail

python=${P130_MUJOCO_PYTHON:-$EW_ROOT/envs/P096/venv312/bin/python}
sdk=${P130_UNITREE_SDK:-$EW_BASE_ROOT/upstream/W20/P032}
mujoco=$("$python" -B -c 'import mujoco; from pathlib import Path; print(Path(mujoco.__file__).parent)')
src="$EW_REPO/simulate/src"
binary="$EW_ROOT/envs/P130/bin/bridge-smoke"
dds="$sdk/thirdparty/lib/x86_64"
sdk_commit=be1afa825809fab7b0f1ebd42db6c25a6e080cdb
[[ "$(git -C "$sdk" rev-parse HEAD)" == "$sdk_commit" ]]
test -f "$mujoco/libmujoco.so.4.2.0"
mkdir -p -- "$(dirname -- "$binary")"

# 使用指定提交中的 SDK 和同包 CycloneDDS，在独立运行环境链接桥接类。
g++ -std=c++17 -O2 -pthread -I "$src" -I "$mujoco/include" -I "$sdk/include" \
    -I "$sdk/thirdparty/include" -I "$sdk/thirdparty/include/ddscxx" \
    "$EW_LAB/bridge_smoke.cc" "$src/joystick/joystick.cc" \
    "$sdk/lib/x86_64/libunitree_sdk2.a" "$mujoco/libmujoco.so.4.2.0" \
    -L "$dds" -lddscxx -lddsc -lyaml-cpp -lfmt -lboost_program_options \
    "-Wl,--disable-new-dtags,-rpath,$mujoco:$dds" -o "$binary"
env -u LD_LIBRARY_PATH ldd "$binary" | tee "$EW_RUN_DIR/ldd.txt"
grep -F "$dds/libddsc.so.0" "$EW_RUN_DIR/ldd.txt"
grep -F "$dds/libddscxx.so.0" "$EW_RUN_DIR/ldd.txt"
