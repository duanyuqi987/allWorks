#!/usr/bin/env bash
set -euo pipefail
phase=${1:-official}
root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../../.." && pwd -P)
if [[ "$phase" == upstream-test ]]; then
    exec bash "$root/tools/run-check.sh" W32 P055 "$phase" 160 -- \
      unshare --user --map-root-user --net --kill-child bash -euc '
        ip link set lo up
        export GOTOOLCHAIN=local GOCACHE="$EW_ROOT/cache/P055/go-build" GOMODCACHE="$EW_ROOT/cache/P055/go-mod"
        export GOWORK=off GOFLAGS="-mod=readonly"
        cd "$EW_REPO"
        go="$GOMODCACHE/golang.org/toolchain@v0.0.1-go1.26.12.linux-amd64/bin/go"
        if [[ ! -x "$go" ]]; then
            go="$EW_ROOT/envs/tools/go1.27.5/go/bin/go"
        fi
        "$go" version
        exec "$go" test -p 5 -count=1 -v ./api
      '
fi
case "$phase" in
    official|contract) ;;
    *) exit 2 ;;
esac
bash "$root/tools/run-check.sh" W32 P055 "$phase" 250 -- \
  unshare --user --map-root-user --net --kill-child bash -euc '
    ip link set lo up
    unset HTTP_PROXY HTTPS_PROXY ALL_PROXY http_proxy https_proxy all_proxy
    export OLLAMA_HOST=127.0.0.1:18155 OLLAMA_MODELS="$EW_RUN_DIR/models"
    export OLLAMA_NO_CLOUD=1 OLLAMA_CONTEXT_LENGTH=1024 CUDA_VISIBLE_DEVICES=-1
    installed="$EW_ROOT/envs/P055/$(git -C "$EW_REPO" rev-parse HEAD)"
    target="$installed/cpu-install"
    if [[ -x "$installed/official/bin/ollama" ]]; then
        target="$installed/official"
    fi
    export LD_LIBRARY_PATH="$target/lib/ollama:$target/lib"
    cd "$EW_RUN_DIR"
    "$target/bin/ollama" serve > "$EW_RUN_DIR/server.log" 2>&1 &
    pid=$!
    trap "kill -KILL $pid 2>/dev/null || true; wait $pid 2>/dev/null || true" EXIT
    for attempt in {1..50}; do
      kill -0 "$pid"
      if curl -fsS --max-time 1 http://127.0.0.1:18155/api/version > "$EW_RUN_DIR/version.json" 2>/dev/null; then
          break
      fi
      sleep .3
    done
    test -s "$EW_RUN_DIR/version.json"
    ln -s "$EW_ROOT/assets/P056/Qwen3.5-0.8B-Q4_0.gguf" "$EW_RUN_DIR/model.gguf"
    printf "FROM ./model.gguf\nPARAMETER num_ctx 1024\nPARAMETER temperature 0\n" > Modelfile
    "$target/bin/ollama" create workcell -f Modelfile
    /usr/bin/python3 "$EW_ROOT/projects/W32/P055/model_case.py" "$1"
  ' bash "$phase"
