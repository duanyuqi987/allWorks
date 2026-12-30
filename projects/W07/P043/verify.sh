#!/usr/bin/env bash
set -euo pipefail

project=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)
root=$(cd -- "$project/../../.." && pwd -P)
repo="$root/upstream/W07/P043"
python="$root/envs/P043/$(git -C "$repo" rev-parse HEAD)/bin/python"
runner="$root/tools/run-check.sh"
asset="$root/assets/P043/scaled_offline.pth"

run_output=$(bash "$runner" W07 P043 official 330 -- bash -euc '
    export PYTHONPATH="$2" OMP_NUM_THREADS=6
    sha256sum "$2/assets/apple.mp4" "$3" > "$EW_RUN_DIR/inputs.sha256"
    exec "$1" "$4/official.py" "$2" "$3"
' _ "$python" "$repo" "$asset" "$project") || { printf '%s\n' "$run_output"; exit 1; }
printf '%s\n' "$run_output"
official_run=${run_output#run=}
official_run=${official_run% exit=*}

bash "$runner" W07 P043 upstream-test 120 -- env PYTHONPATH="$repo" \
    "$python" "$repo/tests/test_bilinear_sample.py" -v
bash "$runner" W07 P043 contract 120 -- env PYTHONPATH="$repo" EW_OFFICIAL_RUN="$official_run" \
    "$python" -m unittest discover -s "$project/tests" -v
