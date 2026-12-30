#!/usr/bin/env bash
set -euo pipefail
# 复用项目官方 PlatformIO native 环境执行主机测试。
rev=$(git -C "$EW_REPO" rev-parse HEAD)
install="$EW_ROOT/envs/P007/$rev"
export PLATFORMIO_CORE_DIR="$install/core"
export PLATFORMIO_SETTING_ENABLE_TELEMETRY=no
export PLATFORMIO_BUILD_FLAGS='-std=c++11 -Iinclude -DPROGMEM="" -DUNIT_TEST=1 -DTARGET_NATIVE -include bsd/string.h -lbsd'
cd "$EW_ROOT/cache/P007/$rev/src"
"$install/bin/pio" test -e native "$@"
