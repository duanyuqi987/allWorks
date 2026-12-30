#!/usr/bin/env bash
set -euo pipefail
# 编译源码仓的三个原始 C 单元，并与主机确定性断言链接。
src="$EW_REPO/components/core/crazyflie"
cd "$EW_RUN_DIR"
gcc -std=gnu11 -Wall -Wextra -O2 -I"$src/modules/interface" -I"$src/utils/interface" \
    "$EW_ROOT/projects/W24/P006/pid-host.c" "$src/modules/src/pid.c" \
    "$src/utils/src/filter.c" "$src/utils/src/num.c" -lm -o pid-host
sha256sum "$src/modules/src/pid.c" "$src/utils/src/filter.c" "$src/utils/src/num.c" pid-host > inputs.sha256
./pid-host
