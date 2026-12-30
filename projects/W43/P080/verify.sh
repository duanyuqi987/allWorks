#!/usr/bin/env bash
set -euo pipefail
phase=${1:-official}
case "$phase" in
    official|contract|upstream-test) ;;
    *) exit 2 ;;
esac
root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../../.." && pwd -P)
bash "$root/tools/run-check.sh" W43 P080 "$phase" 130 -- \
  unshare --user --map-root-user --net --pid --fork --kill-child bash -euc '
    root="$EW_ROOT/envs/P080/$(git -C "$EW_REPO" rev-parse HEAD)/source"
    if [[ "$1" == upstream-test ]]; then
       cd "$root"
       exec node node_modules/@playwright/test/cli.js test test/server-devices.test.ts test/server-annotations.test.ts \
           --workers=1 --reporter=line --output "$EW_RUN_DIR/playwright-artifacts"
    fi
    export MOBILECLI_HOME
    MOBILECLI_HOME=$(mktemp -d /tmp/allworks-P080.XXXXXX)
    trap "mv -T \"$MOBILECLI_HOME\" \"$EW_RUN_DIR/mobilecli-runtime\"" EXIT
    /usr/bin/python3 "$EW_ROOT/tools/probe-mcp-stdio.py" --required mobile_list_available_devices \
         --call mobile_list_available_devices -- node "$root/lib/index.js"
  ' bash "$phase"
