#!/usr/bin/env bash
set -euo pipefail
phase=${1:-official}
case "$phase" in
    official|contract|upstream-test) ;;
    *) exit 2 ;;
esac
root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../../.." && pwd -P)
bash "$root/tools/run-check.sh" W40 P086 "$phase" 270 -- \
  unshare --user --map-root-user --net --kill-child bash -euc '
    ip link set lo up
    unset HTTP_PROXY HTTPS_PROXY ALL_PROXY http_proxy https_proxy all_proxy
    export QDRANT__SERVICE__HOST=127.0.0.1 QDRANT__SERVICE__HTTP_PORT=16333 QDRANT__TELEMETRY_DISABLED=true
    export QDRANT__STORAGE__STORAGE_PATH="$EW_RUN_DIR/storage"
    export QDRANT__SERVICE__MAX_WORKERS=4 QDRANT__STORAGE__OPTIMIZERS__DEFAULT_SEGMENT_NUMBER=2
    server="$EW_ROOT/envs/P086/$(git -C "$EW_REPO" rev-parse HEAD)/bin/qdrant"
    cd "$EW_RUN_DIR"
    "$server" > "$EW_RUN_DIR/server.log" 2>&1 &
    pid=$!
    trap "kill $pid 2>/dev/null || true; wait $pid 2>/dev/null || true" EXIT
    for attempt in {1..60}; do
        kill -0 "$pid"
        if curl -fsS --max-time 1 http://127.0.0.1:16333/readyz > "$EW_RUN_DIR/health.txt" 2>/dev/null; then
            break
        fi
        sleep .3
    done
    test -s "$EW_RUN_DIR/health.txt"
    if [[ "$1" == upstream-test ]]; then
        QDRANT_HOST=127.0.0.1:16333 QDRANT_HOST_HEADERS='\''{"X-Allworks":"course"}'\'' \
            bash -o pipefail "$EW_REPO/tests/basic_api_test.sh"
    else
        /usr/bin/python3 "$EW_ROOT/projects/W40/P086/query_case.py"
    fi
  ' bash "$phase"
