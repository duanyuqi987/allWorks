#!/usr/bin/env bash
set -euo pipefail

host_net=$1
shift
test "$(readlink /proc/self/ns/net)" != "$host_net"
ip link set lo up
test "$(ip -o link show | cut -d: -f2 | tr -d ' ')" = lo
test -z "$(ip -o route show)"
test -z "$(ip -6 route show default)"
printf 'network_namespace=%s\n' "$(readlink /proc/self/ns/net)"
ip -o link show
export MUJOCO_GL=disable OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
unset CYCLONEDDS_URI LD_LIBRARY_PATH
exec "$@"
