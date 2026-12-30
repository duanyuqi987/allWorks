#!/usr/bin/env bash
set -euo pipefail
phase=${1:-official}
case "$phase" in
    official|contract) ;;
    *) exit 2 ;;
esac
root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../../.." && pwd -P)
bash "$root/tools/run-check.sh" W35 P075 "$phase" 120 -- bash -euc '
    python="$EW_ROOT/envs/P075/$(git -C "$EW_REPO" rev-parse HEAD)/bin/python"
    exec bash "$EW_ROOT/tools/run-with-local-llama.sh" "$python" "$EW_ROOT/projects/W35/P075/session_case.py"
'
