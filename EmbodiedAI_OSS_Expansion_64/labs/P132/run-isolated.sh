#!/usr/bin/env bash
set -euo pipefail
# 仿真进程运行在仅有回环接口的网络及 PID 命名空间。
export P132_HOST_NET="$(readlink /proc/self/ns/net)"
export P132_HOST_PID="$(readlink /proc/self/ns/pid)"
exec unshare --user --map-root-user --mount --propagation private --net --pid --fork --mount-proc --kill-child \
    bash "$EW_LAB/session.sh" "$@"
