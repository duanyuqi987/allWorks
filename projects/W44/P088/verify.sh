#!/usr/bin/env bash
set -euo pipefail
phase=${1:-official}
case "$phase" in
    official|contract|upstream-test) ;;
    *) exit 2 ;;
esac
root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../../.." && pwd -P)
bash "$root/tools/run-check.sh" W44 P088 "$phase" 165 -- \
  unshare --user --map-root-user --net --kill-child bash -euc '
    python="$EW_ROOT/envs/P088/$(git -C "$EW_REPO" rev-parse HEAD)/bin/python"
    export XDG_CACHE_HOME="$EW_RUN_DIR/cache" XDG_DATA_HOME="$EW_RUN_DIR/data" XDG_CONFIG_HOME="$EW_RUN_DIR/config"
    export HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1
    if [[ "$1" == upstream-test ]]; then
      cd "$EW_REPO"
      exec "$python" -m pytest --noconftest -o addopts="" -p no:cacheprovider -q \
        tests/test_configurable.py tests/detectors/test_detectors_always.py
    fi
    cd "$EW_RUN_DIR"
    generator=Blank
    [[ "$1" != contract ]] || generator=Lipsum
    "$python" -m garak --target_type "test.$generator" --spec probes.test.Blank \
      --detectors any.AnyOutput -g 1 --report_prefix "$EW_RUN_DIR/fixture"
    "$python" "$EW_ROOT/projects/W44/P088/check_report.py" "$generator"
  ' bash "$phase"
