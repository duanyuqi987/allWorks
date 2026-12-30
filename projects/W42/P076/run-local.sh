#!/usr/bin/env bash
set -euo pipefail
phase=$1
short=$(mktemp -d /tmp/ew76.XXXXXX)
trap 'rm -rf -- "$short"' EXIT
chrome="$EW_ROOT/cache/playwright/chromium_headless_shell-1260/chrome-headless-shell-linux64/chrome-headless-shell"
mkdir -p "$EW_RUN_DIR/tmp" "$EW_RUN_DIR/xdg"
install -d -m 700 "$short/sock"
if [[ "$phase" == official ]]; then
    argv=("$EW_ROOT/projects/W42/P076/local_case.py")
elif [[ "$phase" == upstream ]]; then
    argv=(-m pytest -q -p no:cacheprovider "$EW_REPO/tests/ci/test_local_browser.py" -k 'fresh_chromium_end_to_end or a_launched_browser_has_one_tab or a_launched_browser_downloads_into_the_workspace or two_fresh_browsers_run_side_by_side or a_kept_user_data_dir_keeps_its_cookies')
elif [[ "$phase" == contract ]]; then
    argv=(-m pytest -q -p no:cacheprovider "$EW_REPO/tests/ci/test_local_browser.py" -k 'executable_path_that_is_not_a_file_raises or browser_that_exits_at_start_raises_with_its_stderr or a_kept_user_data_dir_that_exits_at_start_names_the_profile_lock or stop_during_launch_kills_the_browser_being_started')
else
    exit 2
fi
unshare --user --map-root-user --net --pid --fork --mount-proc --kill-child -- \
    env -i PATH=/usr/bin:/bin PYTHONNOUSERSITE=1 PYTHONDONTWRITEBYTECODE=1 \
    EW_ROOT="$EW_ROOT" EW_RUN_DIR="$EW_RUN_DIR" TMPDIR="$EW_RUN_DIR/tmp" \
    XDG_CONFIG_HOME="$EW_RUN_DIR/xdg" XDG_CACHE_HOME="$EW_RUN_DIR/xdg" \
    BH_RUNTIME_DIR="$short/sock" BH_CONFIG_DIR="$EW_RUN_DIR/xdg" BH_AUTH_PATH="$EW_RUN_DIR/xdg/no-auth.json" \
    BROWSER_USE_CONFIG_DIR="$EW_RUN_DIR/xdg" BROWSER_USE_AUTO_LOGIN=0 ANONYMIZED_TELEMETRY=false \
    BH_TELEMETRY=0 BH_TAB_MARKER=0 CHROME="$chrome" \
    bash -c 'ip link set lo up; ip -brief addr; ip route; exec "$@"' shell \
    "$EW_ROOT/envs/P076/venv/bin/python" "${argv[@]}"
