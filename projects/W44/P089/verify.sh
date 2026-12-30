#!/usr/bin/env bash
set -euo pipefail
phase=${1:-official}
case "$phase" in
    official|contract|upstream-test) ;;
    *) exit 2 ;;
esac
root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../../.." && pwd -P)
bash "$root/tools/run-check.sh" W44 P089 "$phase" 180 -- \
  unshare --user --map-root-user --net --kill-child bash -euc '
    unset HTTP_PROXY HTTPS_PROXY ALL_PROXY http_proxy https_proxy all_proxy
    export PROMPTFOO_DISABLE_TELEMETRY=1 PROMPTFOO_CONFIG_DIR="$EW_RUN_DIR/config"
    export CI=true npm_config_cache="$EW_ROOT/cache/npm"
    source="$EW_ROOT/envs/P089/$(git -C "$EW_REPO" rev-parse HEAD)/source"
    cd "$source"
    if [[ "$1" == upstream-test ]]; then
      exec node node_modules/vitest/vitest.mjs run test/assertions/contains.test.ts test/csv.test.ts --maxWorkers 2
    fi
    config="$EW_REPO/test/smoke/fixtures/configs/contains-assertion.yaml"
    if [[ "$1" == contract ]]; then
      config="$EW_RUN_DIR/fixture.yaml"
      cat > "$config" <<CFG
providers:
  - echo
prompts:
  - Inventory fixture ready
tests:
  - assert:
      - type: contains
        value: fixture ready
  - assert:
      - type: contains
        value: unavailable part
CFG
    fi
    code=0
    npm run local -- eval --config "$config" --output "$EW_RUN_DIR/results.json" \
      --no-cache --no-table --no-progress-bar || code=$?
    if [[ "$1" == official ]]; then
        [[ $code == 0 ]]
    else
        [[ $code == 0 || $code == 100 ]]
    fi
    /usr/bin/python3 "$EW_ROOT/projects/W44/P089/check_eval.py" "$1" "$code"
  ' bash "$phase"
