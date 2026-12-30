#!/usr/bin/env bash
set -euo pipefail
phase=$1
src="$EW_ROOT/envs/P078/source"
node=$(command -v node)
chrome=${EW_STAGEHAND_CHROME:-"$EW_ROOT/cache/P078/chrome-161.0.8219.4/chrome-linux64/chrome"}
vitest="$src/node_modules/vitest/vitest.mjs"
tmp=$(mktemp -d /tmp/ew78.XXXXXX)
trap 'rm -rf -- "$tmp"' EXIT
mkdir -p "$EW_RUN_DIR/xdg"
case "$phase" in
    official)
        test -x "$chrome"
        argv=("$vitest" run --maxWorkers=2 --reporter=default --reporter=json --outputFile.json="$EW_RUN_DIR/vitest.json" packages/sdk-ts/tests/browser-runtime/stagehandLaunchConnectSmoke.test.ts)
        ;;
    upstream)
        argv=("$vitest" run --maxWorkers=2 --reporter=default --reporter=json --outputFile.json="$EW_RUN_DIR/vitest.json" packages/sdk-ts/tests/browser/localBrowser.test.ts packages/sdk-ts/tests/runtimeCompatibility.test.ts)
        ;;
    contract)
        test -x "$chrome"
        argv=("$EW_ROOT/projects/W42/P078/browser_case.mjs")
        ;;
    *) exit 2 ;;
esac
cd "$src"
unshare --user --map-root-user --net --pid --fork --mount-proc --kill-child -- \
    env -i PATH="$(dirname "$node"):/usr/bin:/bin" CI=true \
    EW_ROOT="$EW_ROOT" EW_RUN_DIR="$EW_RUN_DIR" TMPDIR="$tmp" \
    XDG_CONFIG_HOME="$EW_RUN_DIR/xdg" XDG_CACHE_HOME="$EW_RUN_DIR/xdg" \
    CHROME_PATH="$EW_ROOT/projects/W42/P078/chrome-local.sh" EW_STAGEHAND_CHROME_BIN="$chrome" DO_NOT_TRACK=1 RAYON_NUM_THREADS=4 \
    bash -c 'ip link set lo up; ip -brief addr; ip route; exec "$@"' shell "$node" "${argv[@]}"
