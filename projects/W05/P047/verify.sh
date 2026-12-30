#!/usr/bin/env bash
set -euo pipefail

project=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)
root=$(cd -- "$project/../../.." && pwd -P)
source_dir="$root/upstream/W05/P047"
commit=$(git -C "$source_dir" rev-parse HEAD)
python="$root/envs/P047/$commit/bin/python"
runner="$root/tools/run-check.sh"
export OPEN3D_DATA_ROOT="$root/assets/P047" OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=1

run_output=$(bash "$runner" W05 P047 official 240 -- bash -euc '
    archive="$OPEN3D_DATA_ROOT/download/DemoICPPointClouds/DemoICPPointClouds.zip"
    sha256sum "$archive" > "$EW_RUN_DIR/inputs.sha256"
    exec "$1" "$2/official.py" "$3"
' _ "$python" "$project" "$source_dir") || { printf '%s\n' "$run_output"; exit 1; }
printf '%s\n' "$run_output"
official_run=${run_output#run=}
official_run=${official_run% exit=*}

bash "$runner" W05 P047 upstream-test 120 -- bash -euc '
    cd -- "$2/python/test"
    export PYTHONPATH="$PWD"
    exec "$1" -m pytest -p no:cacheprovider -q t/registration/test_registration.py
' _ "$python" "$source_dir"
bash "$runner" W05 P047 contract 120 -- env EW_OFFICIAL_RUN="$official_run" \
    "$python" -m unittest discover -s "$project/tests" -v
