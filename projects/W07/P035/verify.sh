#!/usr/bin/env bash
set -euo pipefail

project=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)
root=$(cd -- "$project/../../.." && pwd -P)
repo="$root/upstream/W07/P035"
python="$root/envs/P035/$(git -C "$repo" rev-parse HEAD)/bin/python"
runner="$root/tools/run-check.sh"

# 两个官方分支分别保存标准输出、固定输入和模型文件摘要。
run_case() {
    bash "$runner" W07 P035 official 360 -- bash -euc '
        export PYTHONPATH="$2:$2/grounding_dino" HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1
        export HF_HOME="$EW_ROOT/cache/huggingface/P035" OMP_NUM_THREADS=6
        sha256sum "$2/notebooks/images/truck.jpg" "$2/assets/tracking_car.mp4" \
            "$EW_ROOT/assets/P035/sam2.1_hiera_tiny.pt" "$EW_ROOT/assets/P036/groundingdino_swint_ogc.pth" \
            "$EW_ROOT"/assets/P036/bert-base-uncased-*/* > "$EW_RUN_DIR/inputs.sha256"
        exec "$1" "$3/$4.py" "$2" "$EW_ROOT/assets"
    ' _ "$python" "$repo" "$project" "$1"
}

output=$(run_case official) || { printf '%s\n' "$output"; exit 1; }
printf '%s\n' "$output"
image_run=${output#run=}
image_run=${image_run% exit=*}
output=$(run_case tracking) || { printf '%s\n' "$output"; exit 1; }
printf '%s\n' "$output"
video_run=${output#run=}
video_run=${video_run% exit=*}
bash "$runner" W07 P035 contract 90 -- env PYTHONPATH="$repo" \
    EW_IMAGE_RUN="$image_run" EW_VIDEO_RUN="$video_run" "$python" -m unittest discover -s "$project/tests" -v
