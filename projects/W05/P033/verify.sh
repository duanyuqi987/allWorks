#!/usr/bin/env bash
set -euo pipefail

project=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)
root=$(cd -- "$project/../../.." && pwd -P)
source_dir="$root/upstream/W05/P033"
commit=$(git -C "$source_dir" rev-parse HEAD)
python="$root/envs/P033/$commit/bin/python"
runner="$root/tools/run-check.sh"

run_output=$(bash "$runner" W05 P033 official 120 -- bash -euc '
    sha256sum "$2"/samples/data/left??.jpg > "$EW_RUN_DIR/inputs.sha256"
    exec "$1" "$3/official.py" "$2" "$EW_RUN_DIR/debug"
' _ "$python" "$source_dir" "$project") || { printf '%s\n' "$run_output"; exit 1; }
printf '%s\n' "$run_output"
official_run=${run_output#run=}
official_run=${official_run% exit=*}

bash "$runner" W05 P033 upstream-test 120 -- bash -euc '
    cd -- "$2/modules/python/test"
    python=$1
    shift 2
    exec "$python" -m unittest -v "$@"
' _ "$python" "$source_dir" \
    test_legacy.Hackathon244Tests.test_projectPoints \
    test_legacy.Hackathon244Tests.test_estimateAffine3D \
    test_legacy.Hackathon244Tests.test_imencode
bash "$runner" W05 P033 contract 120 -- env EW_OFFICIAL_RUN="$official_run" \
    "$python" -m unittest discover -s "$project/tests" -v
