#!/usr/bin/env bash
set -euo pipefail
# 启动官方 Configurator-only SITL，读取本机 MSP 握手。
ip link set lo up
rev=$(git -C "$EW_REPO" rev-parse HEAD)
cd "$EW_RUN_DIR"
simulators=("$EW_ROOT/envs/P004/$rev/build/"*_SITL)
test "${#simulators[@]}" -eq 1
sha256sum "${simulators[0]}" > inputs.sha256
"${simulators[0]}" --path "$PWD/eeprom.bin" > sitl.log 2>&1 &
simulator=$!
trap 'kill -KILL "$simulator" 2>/dev/null || true; wait "$simulator" 2>/dev/null || true' EXIT
/usr/bin/python3 "$EW_ROOT/projects/W23/P004/msp-probe.py" "$@"
