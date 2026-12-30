#!/usr/bin/env bash
set -euo pipefail
phase=${1:-official}
case "$phase" in
    official|contract|upstream-test) ;;
    *) exit 2 ;;
esac
root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../../.." && pwd -P)
bash "$root/tools/run-check.sh" W39 P071 "$phase" 180 -- \
  unshare --user --map-root-user --net --kill-child bash -euc '
    ip link set lo up
    unset HTTP_PROXY HTTPS_PROXY ALL_PROXY http_proxy https_proxy all_proxy
    export PLAYWRIGHT_BROWSERS_PATH="$EW_ROOT/cache/playwright" CRAWL4_AI_BASE_DIRECTORY="$EW_RUN_DIR"
    python="$EW_ROOT/envs/P071/$(git -C "$EW_REPO" rev-parse HEAD)/bin/python"
    if [[ "$1" == upstream-test ]]; then
      cd "$EW_REPO"
      exec "$python" -m pytest -o addopts="" -p no:cacheprovider -q \
         tests/test_markdown_quoted_link_title.py tests/test_markdown_preserved_void.py tests/test_markdown_error_logged.py
    fi
    cd "$EW_RUN_DIR"
    exec "$python" "$EW_ROOT/projects/W39/P071/crawl_case.py" "$1"
  ' bash "$phase"
