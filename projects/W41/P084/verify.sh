#!/usr/bin/env bash
set -euo pipefail
phase=${1:-official}
case "$phase" in
    official|contract|upstream-test) ;;
    *) exit 2 ;;
esac
root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../../.." && pwd -P)
bash "$root/tools/run-check.sh" W41 P084 "$phase" 140 -- \
  unshare --user --map-root-user --net --kill-child bash -euc '
    ip link set lo up
    unset HTTP_PROXY HTTPS_PROXY ALL_PROXY http_proxy https_proxy all_proxy
    python="$EW_ROOT/envs/P084/$(git -C "$EW_REPO" rev-parse HEAD)/bin/python"
    export MEM0_TELEMETRY=false MEM0_DIR="$EW_RUN_DIR/mem0"
    if [[ "$1" == upstream-test ]]; then
      exec "$python" -m pytest --noconftest --import-mode=importlib -o addopts="" -p no:cacheprovider -q \
          "$EW_REPO/tests/memory/test_memory_utils.py"
    fi
    exec "$python" "$EW_ROOT/projects/W41/P084/memory_case.py" "$1"
  ' bash "$phase"
