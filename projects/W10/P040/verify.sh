#!/usr/bin/env bash
set -euo pipefail
case "${1:-}" in
  official|contract) ;;
  *) printf 'usage: %s official|contract\n' "$0" >&2; exit 2;;
esac
root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../../.." && pwd -P)
phase=$1
bash "$root/tools/run-check.sh" W10 P040 "$phase" 600 -- bash -c '
set -euo pipefail
unset LD_LIBRARY_PATH
export OMP_NUM_THREADS=4 MKL_NUM_THREADS=4
repo="$EW_ROOT/upstream/W10/P040"
pinned=$(git -C "$repo" rev-parse HEAD)
sha256sum "$EW_ROOT/assets/P040/model.safetensors" "$repo/examples/kitchen/images/00.png" \
    "$repo/examples/kitchen/images/01.png" > "$EW_RUN_DIR/inputs.sha256"
"$EW_ROOT/envs/P040/$pinned/bin/python" "$EW_ROOT/projects/W10/P040/run_case.py" "$1"
' bash "$phase"
