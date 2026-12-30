#!/usr/bin/env bash
set -euo pipefail
case "${1:-}" in
  official|contract) ;;
  *) printf 'usage: %s official|contract\n' "$0" >&2; exit 2;;
esac
root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../../.." && pwd -P)
bash "$root/tools/run-check.sh" W10 P041 "$1" 600 -- bash -c '
set -euo pipefail
unset LD_LIBRARY_PATH
export OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 HF_HUB_OFFLINE=1 HF_HUB_DISABLE_IMPLICIT_TOKEN=1
pinned=$(git -C "$EW_ROOT/upstream/W10/P041" rev-parse HEAD)
export EW_MAST3R_SOURCE="$EW_ROOT/cache/P041/checkout-$pinned"
fixture="$EW_MAST3R_SOURCE/dust3r/croco/assets"
sha256sum "$EW_ROOT/assets/P041/"{model.safetensors,config.json} "$fixture/"{Chateau1.png,Chateau2.png} > "$EW_RUN_DIR/inputs.sha256"
"$EW_ROOT/envs/P041/$pinned/bin/python" "$EW_ROOT/projects/W10/P041/run_case.py" "$1"
' bash "$1"
