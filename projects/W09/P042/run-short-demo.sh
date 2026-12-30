#!/usr/bin/env bash
set -euo pipefail
source "$EW_ROOT/projects/W09/P042/cuda-environment.sh"

revision=$(git -C "$EW_REPO" rev-parse HEAD)
source="$EW_ROOT/envs/P042/$revision/source"
scene="$EW_ROOT/assets/P042/mustard0-short/mustard0"
output="$EW_RUN_DIR/demo"
python="$EW_ROOT/envs/P042/venv/bin/python"

# 上游入口会清理 debug_dir，只传入本次验证生成的全新目录。
[[ "$output" == "$EW_ROOT/runs/W09/P042/"*/demo && "$output" =~ ^[[:alnum:]_./-]+$ && ! -e "$output" ]]
[[ -f "$scene/mesh/textured_simple.obj" && -f "$scene/cam_K.txt" ]]
cmp "$source/run_demo.py" "$EW_REPO/run_demo.py"
export TMPDIR="$EW_RUN_DIR/tmp" TORCH_FORCE_WEIGHTS_ONLY_LOAD=1
mkdir -p "$TMPDIR"
cd "$source"
# 官方代码把临时网格写入 /tmp，通过专用挂载归入本次记录。
unshare --user --map-root-user --net --mount --propagation private --kill-child \
    bash -euc 'mount --bind "$TMPDIR" /tmp; exec "$@"' foundationpose \
    "$python" run_demo.py --mesh_file "$scene/mesh/textured_simple.obj" \
    --test_scene_dir "$scene" --debug 0 --debug_dir "$output"
"$python" "$EW_ROOT/projects/W09/P042/check-poses.py" "$scene" "$output/ob_in_cam"
