#!/usr/bin/env bash
set -euo pipefail
phase=$1
py="$EW_ROOT/envs/P079/release-0.36.11/bin/python"
cli="$EW_ROOT/assets/P079/cli-0.36.11/cua"
mkdir -p "$EW_RUN_DIR/tmp" "$EW_RUN_DIR/xdg" "$EW_RUN_DIR/cua-state"
case "$phase" in
    official|contract)
        argv=(bash "$EW_ROOT/projects/W43/P079/desktop.sh" "$phase")
        ;;
    upstream)
        argv=("$py" -m pytest -q -p no:cacheprovider
            "$EW_REPO/libs/cua/python/tests/test_images.py"
            "$EW_REPO/libs/cua/python/tests/test_redact.py"
            "$EW_REPO/libs/python/cua-sandbox/tests/test_local_runtime_shape.py"
            "$EW_REPO/libs/python/cua-sandbox/tests/test_image.py")
        ;;
    *) exit 2 ;;
esac
unshare --user --map-root-user --net --pid --fork --mount-proc --mount --kill-child -- \
    env -i PATH=/usr/bin:/bin PYTHONNOUSERSITE=1 PYTHONDONTWRITEBYTECODE=1 \
    EW_ROOT="$EW_ROOT" EW_RUN_DIR="$EW_RUN_DIR" TMPDIR="$EW_RUN_DIR/tmp" \
    XDG_CONFIG_HOME="$EW_RUN_DIR/xdg" XDG_CACHE_HOME="$EW_RUN_DIR/xdg" \
    CUA_HOME="$EW_RUN_DIR/cua-state" CUA_CLI_BINARY="$cli" \
    CUA_TELEMETRY=0 CUA_TELEMETRY_FORBID_NETWORK=1 DO_NOT_TRACK=1 CUA_TEST=1 \
    bash -c 'set -eu; mount -t tmpfs -o mode=1777 tmpfs /tmp; ip link set lo up; ip -brief addr; ip route; exec "$@"' shell "${argv[@]}"
