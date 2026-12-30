#!/usr/bin/env bash
set -euo pipefail
phase=${1:-official}
case "$phase" in
    official|contract|upstream-test) ;;
    *) exit 2 ;;
esac
root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../../.." && pwd -P)
bash "$root/tools/run-check.sh" W41 P083 "$phase" 250 -- \
  unshare --user --map-root-user --net --kill-child bash -euc '
    ip link set lo up
    unset HTTP_PROXY HTTPS_PROXY ALL_PROXY http_proxy https_proxy all_proxy COGNEE_API_TOKEN COGNEE_API_URL
    unset LLM_API_KEY OPENAI_API_KEY EMBEDDING_API_KEY
    export DATA_ROOT_DIRECTORY="$EW_RUN_DIR/data" SYSTEM_ROOT_DIRECTORY="$EW_RUN_DIR/system"
    export XDG_CACHE_HOME="$EW_RUN_DIR/cache" TELEMETRY_DISABLED=true
    export COGNEE_LOG_LEVEL=ERROR
    target="$EW_ROOT/envs/P083/$(git -C "$EW_REPO" rev-parse HEAD)"
    export PATH="$target/bin:$PATH"
    if [[ "$1" == upstream-test ]]; then
      cd "$EW_REPO"
      exec "$target/bin/python" -m pytest -o addopts="" -p no:cacheprovider -q \
        cognee/tests/unit/modules/retrieval/code_search_index_test.py \
        cognee/tests/unit/api/v1/search/test_code_search_dispatch.py
    fi
    cd "$EW_RUN_DIR"
    exec "$target/bin/python" "$EW_ROOT/projects/W41/P083/code_graph_case.py" "$1"
  ' bash "$phase"
