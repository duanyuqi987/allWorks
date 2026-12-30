#!/usr/bin/env bash
set -euo pipefail
phase=${1:-official}
case "$phase" in
    official|contract|upstream-test) ;;
    *) exit 2 ;;
esac
root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../../.." && pwd -P)
bash "$root/tools/run-check.sh" W34 P057 "$phase" 270 -- \
  unshare --user --map-root-user --net --kill-child bash -euc '
    python="$EW_ROOT/envs/P057/$(git -C "$EW_REPO" rev-parse HEAD)/bin/python"
    export OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 HF_HUB_OFFLINE=1 PYTHONDONTWRITEBYTECODE=1
    if [[ "$1" == upstream-test ]]; then
      cd "$EW_REPO"
      export PYTHONPATH="$EW_REPO/src/chatterbox"
      exec "$python" -m unittest discover -s tests -v
    fi
    cd "$EW_RUN_DIR"
    exec "$python" "$EW_ROOT/projects/W34/P057/nano_case.py" "$1"
  ' bash "$phase"
