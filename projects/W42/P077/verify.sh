#!/usr/bin/env bash
set -euo pipefail
phase=${1:-official}
case "$phase" in
    official|contract|upstream-test) ;;
    *) exit 2 ;;
esac
root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../../.." && pwd -P)
bash "$root/tools/run-check.sh" W42 P077 "$phase" 130 -- \
  unshare --user --map-root-user --net --kill-child bash -euc '
    ip link set lo up
    unset HTTP_PROXY HTTPS_PROXY ALL_PROXY http_proxy https_proxy all_proxy
    source="$EW_ROOT/envs/P077/$(git -C "$EW_REPO" rev-parse HEAD)/source"
    browser="$EW_ROOT/cache/playwright/chromium_headless_shell-1260/chrome-headless-shell-linux64/chrome-headless-shell"
    if [[ "$1" == upstream-test ]]; then
      cd "$source"
      exec node node_modules/@playwright/test/cli.js test tests/cli.spec.ts \
          --workers=1 --reporter=line --output "$EW_RUN_DIR/upstream-results"
    fi
    mkdir -p "$EW_RUN_DIR/fixture"
    printf "%s\n" "<!doctype html><html lang=en><title>AllWorks Browser Fixture</title><h1>Local calibration sample</h1>" \
        > "$EW_RUN_DIR/fixture/index.html"
    /usr/bin/python3 -m http.server 18777 --bind 127.0.0.1 --directory "$EW_RUN_DIR/fixture" \
        > "$EW_RUN_DIR/http.log" 2>&1 &
    server=$!
    cleanup() {
      kill -KILL "$server" 2>/dev/null || true
      wait "$server" 2>/dev/null || true
    }
    trap cleanup EXIT
    for attempt in {1..25}; do
      curl -fsS --max-time 1 http://127.0.0.1:18777/ > /dev/null 2>&1 && break
      sleep .2
    done
    cd "$EW_RUN_DIR"
    endpoint=http://127.0.0.1:18777/
    expected="Local calibration sample"
    if [[ "$1" == contract ]]; then
        endpoint+=missing.html
        expected="Error response"
    fi
    arguments=$(/usr/bin/python3 -c '\''import json,sys; print(json.dumps({"url":sys.argv[1]}))'\'' "$endpoint")
    /usr/bin/python3 "$EW_ROOT/tools/probe-mcp-stdio.py" --required browser_navigate \
      --call browser_navigate --arguments "$arguments" -- node "$source/cli.js" \
      --headless --no-sandbox --isolated --executable-path "$browser"
    /usr/bin/python3 "$EW_ROOT/projects/W42/P077/check_page.py" "$expected"
  ' bash "$phase"
