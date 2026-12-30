#!/usr/bin/env bash
set -euo pipefail

phase=${1:-official}
case "$phase" in
    official|contract) ;;
    *) exit 2 ;;
esac
root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../../.." && pwd -P)
bash "$root/tools/run-check.sh" W45 P092 "$phase" 115 -- \
  unshare --user --map-root-user --net --kill-child bash -euc '
    ip link set lo up
    unset HTTP_PROXY HTTPS_PROXY ALL_PROXY http_proxy https_proxy all_proxy
    export NO_PROXY=127.0.0.1,localhost
    temporal="$EW_ROOT/envs/P092/cli-1.11.0/temporal"
    python="$EW_ROOT/envs/P092/sdk/bin/python"
    "$temporal" server start-dev --ip 127.0.0.1 --port 17233 --headless > "$EW_RUN_DIR/server.log" 2>&1 &
    pid=$!
    trap "kill $pid 2>/dev/null || true; wait $pid 2>/dev/null || true" EXIT
    for attempt in {1..35}; do
        kill -0 "$pid"
        if timeout 3 "$temporal" operator namespace list --address 127.0.0.1:17233 -o json \
            > "$EW_RUN_DIR/namespaces.json" 2>"$EW_RUN_DIR/readiness.log"; then
            break
        fi
        sleep .25
    done
    rg -q ""default"" "$EW_RUN_DIR/namespaces.json"
    "$python" "$EW_ROOT/projects/W45/P092/workflow_case.py"
    "$temporal" workflow list --address 127.0.0.1:17233 -o json > "$EW_RUN_DIR/workflows.json"
  '
