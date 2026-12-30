#!/usr/bin/env bash
set -euo pipefail
# 所有 ROS 和 ROSA 进程只在此子命名空间里可见。
export P133_HOST_NET="$(readlink /proc/self/ns/net)"
export P133_HOST_PID="$(readlink /proc/self/ns/pid)"
exec unshare --user --map-root-user --mount --propagation private --net --pid --fork --mount-proc --kill-child \
    bash "$EW_LAB/session.sh" "$@"
