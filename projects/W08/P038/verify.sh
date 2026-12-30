#!/usr/bin/env bash
set -euo pipefail

project=$(cd -- "$(dirname -- "$0")" && pwd -P)
root=$(cd -- "$project/../../.." && pwd -P)
repo="$root/upstream/W08/P038"
python="$root/envs/P038/$(git -C "$repo" rev-parse HEAD)/bin/python"
runner="$root/tools/run-check.sh"
checkpoint="$root/assets/P038/depth_pro.pt"

output=$(bash "$runner" W08 P038 official 500 -- bash -euc '
    export PYTHONPATH="$2/src" MPLBACKEND=Agg MPLCONFIGDIR="$EW_RUN_DIR/matplotlib" OMP_NUM_THREADS=10
    sha256sum "$2/data/example.jpg" "$3" > "$EW_RUN_DIR/inputs.sha256"
    exec "$1" "$4/official.py" "$2" "$3"
' _ "$python" "$repo" "$checkpoint" "$project") || { printf '%s\n' "$output"; exit 1; }
printf '%s\n' "$output"
official_run=${output#run=}
official_run=${official_run% exit=*}
bash "$runner" W08 P038 contract 120 -- env PYTHONPATH="$repo/src" EW_OFFICIAL_RUN="$official_run" \
    "$python" -m unittest discover -s "$project/tests" -v
