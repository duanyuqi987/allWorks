#!/usr/bin/env bash
set -euo pipefail
repo="$EW_ROOT/upstream/W19/P029"
python="$EW_ROOT/envs/P029/sim2sim-cpu/bin/python"
modules="$repo/neural_wbc"
cache="$EW_ROOT/cache/P029"
export PYTHONPATH="$modules/core:$modules/data:$modules/inference_env:$modules/mujoco_wrapper:$modules/student_policy:$modules/teacher_policy:$repo/third_party/mujoco_viewer:$cache/phc:$cache/smplsim-skeleton"
export PYTHONNOUSERSITE=1 OMP_NUM_THREADS=3 OPENBLAS_NUM_THREADS=3
if [[ ${1:-} == --upstream ]]; then
    "$python" -m unittest discover -v -s "$modules/mujoco_wrapper/tests"
elif [[ ${1:-} == --as-shipped ]]; then
    "$python" "$modules/inference_env/scripts/mujoco_viewer_player.py" --headless --max_iterations 20
else
    "$python" "$EW_ROOT/projects/W19/P029/replay.py" "$@"
fi
