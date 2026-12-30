#!/usr/bin/env bash
set -euo pipefail
phase=${1:-official}
case "$phase" in
    official|contract|upstream-test) ;;
    *) exit 2 ;;
esac
root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../../.." && pwd -P)
bash "$root/tools/run-check.sh" W38 P069 "$phase" 170 -- \
  unshare --user --map-root-user --net --kill-child bash -euc '
    export CREWAI_DISABLE_TELEMETRY=true OTEL_SDK_DISABLED=true XDG_DATA_HOME="$EW_RUN_DIR/data"
    python="$EW_ROOT/envs/P069/$(git -C "$EW_REPO" rev-parse HEAD)/bin/python"
    if [[ "$1" == upstream-test ]]; then
      cd "$EW_REPO/lib/crewai"
      exec "$python" -m pytest --noconftest -o addopts="" -p no:cacheprovider -q tests/test_flow_persistence.py
    fi
    cd "$EW_RUN_DIR"
    exec "$python" "$EW_ROOT/projects/W38/P069/flow_case.py" "$1"
  ' bash "$phase"
