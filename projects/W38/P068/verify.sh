#!/usr/bin/env bash
set -euo pipefail
root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../../.." && pwd -P)
phase=${1:-official}
case "$phase" in
    official|contract) ;;
    *) exit 2 ;;
esac
bash "$root/tools/run-check.sh" W38 P068 "$phase" 150 -- \
    unshare --user --map-root-user --net --kill-child bash -euc '
    ip link set lo up
    unset LD_LIBRARY_PATH HTTP_PROXY HTTPS_PROXY ALL_PROXY http_proxy https_proxy all_proxy
    export XDG_CACHE_HOME="$EW_ROOT/cache/P068"
    export DSPY_CACHEDIR="$EW_ROOT/cache/P068/dspy"
    export EW_LOCAL_API="http://127.0.0.1:18082/v1"
    export NO_PROXY=127.0.0.1,localhost
    llama_rev=$(git -C "$EW_ROOT/upstream/W32/P056" rev-parse HEAD)
    dspy_rev=$(git -C "$EW_ROOT/upstream/W38/P068" rev-parse HEAD)
    server="$EW_ROOT/envs/P056/$llama_rev/build/bin/llama-server"
    model="$EW_ROOT/assets/P056/Qwen3.5-0.8B-Q4_0.gguf"
    sha256sum "$model" > "$EW_RUN_DIR/inputs.sha256"
    "$server" --model "$model" --alias workcell --host 127.0.0.1 --port 18082 \
        -ngl 0 -t 6 -c 1024 --reasoning-budget 0 \
        --chat-template-kwargs "{\"enable_thinking\":false}" >"$EW_RUN_DIR/server.log" 2>&1 &
    server_pid=$!
    trap "kill $server_pid 2>/dev/null || true; wait $server_pid 2>/dev/null || true" EXIT
    for attempt in {1..80}; do
        kill -0 "$server_pid"
        if curl -fsS --max-time 1 http://127.0.0.1:18082/health >/dev/null 2>&1; then
            "$EW_ROOT/envs/P068/$dspy_rev/bin/python" "$EW_ROOT/projects/W38/P068/predict_local.py"
            exit
        fi
        sleep .25
    done
    echo "local model server did not become ready" >&2
    exit 1
'
