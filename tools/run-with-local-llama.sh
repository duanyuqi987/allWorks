#!/usr/bin/env bash
set -euo pipefail
: "${EW_ROOT:?run via run-check.sh}" "${EW_RUN_DIR:?}"
(( $# )) || exit 2
exec unshare --user --map-root-user --net --kill-child bash -euc '
    ip link set lo up
    unset LD_LIBRARY_PATH HTTP_PROXY HTTPS_PROXY ALL_PROXY http_proxy https_proxy all_proxy
    export NO_PROXY=127.0.0.1,localhost
    export EW_LOCAL_API=http://127.0.0.1:18082/v1
    export OPENAI_API_KEY=local-only
    rev=$(git -C "$EW_ROOT/upstream/W32/P056" rev-parse HEAD)
    server="$EW_ROOT/envs/P056/$rev/build/bin/llama-server"
    model="$EW_ROOT/assets/P056/Qwen3.5-0.8B-Q4_0.gguf"
    sha256sum "$model" > "$EW_RUN_DIR/inputs.sha256"
    "$server" --model "$model" --alias workcell --host 127.0.0.1 --port 18082 \
        -ngl 0 -t 4 -c 1024 --reasoning-budget 0 \
        --chat-template-kwargs "{\"enable_thinking\":false}" > "$EW_RUN_DIR/local-llama.log" 2>&1 &
    server_pid=$!
    trap "kill $server_pid 2>/dev/null || true; wait $server_pid 2>/dev/null || true" EXIT
    for attempt in {1..80}; do
        kill -0 "$server_pid"
        if curl -fsS --max-time 1 http://127.0.0.1:18082/health >/dev/null 2>&1; then
            "$@"
            exit
        fi
        sleep .25
    done
    echo "local model server did not become ready" >&2
    exit 1
' bash "$@"
