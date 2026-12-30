#!/usr/bin/env bash
set -euo pipefail
root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../../.." && pwd -P)
case "${1:-contract}" in
  official|contract) phase=${1:-contract} ;;
  *) printf 'usage: %s [contract|official AUTHORIZED_WEIGHTS.pth]\n' "$0" >&2; exit 2;;
esac
if [[ "$phase" == official ]]; then
    [[ $# == 2 && -f "$2" ]]
    weights=$(realpath -- "$2")
else
    weights=""
fi
bash "$root/tools/run-check.sh" W11 P044 "$phase" 300 -- bash -c '
set -euo pipefail
unset LD_LIBRARY_PATH
export OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 TORCH_HOME="$EW_ROOT/cache/P044/torch"
sha=$(git -C "$EW_ROOT/upstream/W11/P044" rev-parse HEAD)
args=()
if [[ -n "$1" ]]; then
    sha256sum "$1" > "$EW_RUN_DIR/inputs.sha256"
    args+=(--weights "$1")
fi
"$EW_ROOT/envs/P044/$sha/bin/python" "$EW_ROOT/projects/W11/P044/run_case.py" "${args[@]}"
' bash "$weights"
