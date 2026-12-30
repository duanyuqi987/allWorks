#!/usr/bin/env bash
set -euo pipefail

project=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)
root=$(cd -- "$project/../../.." && pwd -P)
repo="$root/upstream/W08/P037"
python="$root/envs/P037/$(git -C "$repo" rev-parse HEAD)/bin/python"
runner="$root/tools/run-check.sh"
asset="$root/assets/P037/depth_anything_v2_vits.pth"

run_output=$(bash "$runner" W08 P037 official 240 -- bash -euc '
    export PYTHONPATH="$2" MPLBACKEND=Agg MPLCONFIGDIR="$EW_RUN_DIR/matplotlib" OMP_NUM_THREADS=6
    sha256sum "$2/assets/examples/demo01.jpg" "$3" > "$EW_RUN_DIR/inputs.sha256"
    exec "$1" "$4/official.py" "$2" "$3"
' _ "$python" "$repo" "$asset" "$project") || { printf '%s\n' "$run_output"; exit 1; }
printf '%s\n' "$run_output"
official_run=${run_output#run=}
official_run=${official_run% exit=*}

bash "$runner" W08 P037 contract 120 -- env PYTHONPATH="$repo" EW_OFFICIAL_RUN="$official_run" \
    "$python" -m unittest discover -s "$project/tests" -v
