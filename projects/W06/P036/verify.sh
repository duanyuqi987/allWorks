#!/usr/bin/env bash
set -euo pipefail

project=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)
root=$(cd -- "$project/../../.." && pwd -P)
source_dir="$root/upstream/W06/P036"
commit=$(git -C "$source_dir" rev-parse HEAD)
python="$root/envs/P036/$commit/bin/python"
runner="$root/tools/run-check.sh"

# 同一输入分别实际运行普通阈值与全部过滤阈值，保留各自输出。
run_case() {
    bash "$runner" W06 P036 "$1" 300 -- bash -euc '
        export PYTHONPATH="$2" HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 OMP_NUM_THREADS=6
        export HF_HOME="$EW_ROOT/cache/huggingface/P036"
        bert="$3/bert-base-uncased-86b5e0934494bd15c9632b12f734a8a67f723594"
        sha256sum "$2/.asset/cat_dog.jpeg" "$3/groundingdino_swint_ogc.pth" "$bert/"* > "$EW_RUN_DIR/inputs.sha256"
        exec "$1" "$4/official.py" "$2" "$3" "$EW_RUN_DIR/case" --box-threshold "$5"
    ' _ "$python" "$source_dir" "$root/assets/P036" "$project" "$2"
}

run_output=$(run_case official 0.3) || { printf '%s\n' "$run_output"; exit 1; }
printf '%s\n' "$run_output"
official_run=${run_output#run=}
official_run=${official_run% exit=*}
run_output=$(run_case contract 1.0) || { printf '%s\n' "$run_output"; exit 1; }
printf '%s\n' "$run_output"
empty_run=${run_output#run=}
empty_run=${empty_run% exit=*}

bash "$runner" W06 P036 contract 120 -- env PYTHONPATH="$source_dir" \
    EW_OFFICIAL_RUN="$official_run" EW_EMPTY_RUN="$empty_run" \
    "$python" -m unittest discover -s "$project/tests" -v
