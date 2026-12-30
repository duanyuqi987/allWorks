#!/usr/bin/env bash
set -euo pipefail

phase=${1:-official}
case "$phase" in
    official|upstream-test|contract) ;;
    *) exit 2 ;;
esac
root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../../.." && pwd -P)
bash "$root/tools/run-check.sh" W35 P062 "$phase" 185 -- \
  unshare --user --map-root-user --net --kill-child bash -euc '
    python="$EW_ROOT/envs/P062/$(git -C "$EW_REPO" rev-parse HEAD)/bin/python"
    case "$1" in
      official)
        exec /usr/bin/python3 "$EW_ROOT/tools/expect-process-line.py" "Heartbeat timeout detected" \
            "$python" "$EW_REPO/examples/observability/observability-heartbeats.py"
        ;;
      upstream-test)
        exec "$python" -m pytest -o addopts="" -p no:cacheprovider -q "$EW_REPO/tests/test_pipeline.py" -k "pipeline or flush"
        ;;
      contract) exec "$python" "$EW_ROOT/projects/W35/P062/frame_contract.py" ;;
    esac
  ' bash "$phase"
