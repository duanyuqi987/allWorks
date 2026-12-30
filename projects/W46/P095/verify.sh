#!/usr/bin/env bash
set -euo pipefail
phase=${1:-official}
case "$phase" in
    official|upstream-test|contract) ;;
    *) exit 2 ;;
esac
root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../../.." && pwd -P)
bash "$root/tools/run-check.sh" W46 P095 "$phase" 140 -- \
  unshare --user --map-root-user --net --kill-child bash -euc '
    ip link set lo up
    unset HTTP_PROXY HTTPS_PROXY ALL_PROXY http_proxy https_proxy all_proxy
    source_tree="$EW_ROOT/envs/P095/$(git -C "$EW_REPO" rev-parse HEAD)/source"
    export EW_KUMA_SOURCE="$source_tree" DATA_DIR="$EW_RUN_DIR/data"
    cd "$source_tree"
    if [[ "$1" == upstream-test ]]; then
      exec node --test --test-force-exit test/backend-test/monitor-conditions/test-operators.js \
          test/backend-test/monitor-conditions/test-evaluator.js
    fi
    export UPTIME_KUMA_HOST=127.0.0.1 UPTIME_KUMA_PORT=15301 UPTIME_KUMA_DB_TYPE=sqlite
    node server/server.js > "$EW_RUN_DIR/server.log" 2>&1 &
    pid=$!
    trap "kill $pid 2>/dev/null || true; wait $pid 2>/dev/null || true" EXIT
    for attempt in {1..70}; do
        kill -0 "$pid"
        if curl -fsS --max-time 1 "http://127.0.0.1:15301/socket.io/?EIO=4&transport=polling" \
            > "$EW_RUN_DIR/socket-readiness.txt" 2>/dev/null && rg -q "^0[{]" "$EW_RUN_DIR/socket-readiness.txt"; then
            node "$EW_ROOT/projects/W46/P095/monitor_case.cjs"
            exit
        fi
        sleep .25
    done
    echo "Uptime Kuma did not reach its local HTTP entry point" >&2
    exit 1
  ' bash "$phase"
