#!/usr/bin/env bash
set -euo pipefail
repo="$EW_ROOT/upstream/W17/P025"
rev=$(git -C "$repo" rev-parse HEAD)
python="$EW_ROOT/envs/P025/$rev/bin/python"
export OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4
unset LD_LIBRARY_PATH
if [[ ${1:-} == --upstream ]]; then
    cd "$repo"
    exec "$python" -m pytest -q -p no:cacheprovider tests
fi
sha256sum "$EW_ROOT/assets/P025/walk/walk1_subject1.bvh" \
    "$repo/assets/unitree_g1/g1_mocap_29dof.xml" \
    "$repo/general_motion_retargeting/ik_configs/bvh_lafan1_to_g1.json" > "$EW_RUN_DIR/inputs.sha256"
exec "$python" "$EW_ROOT/projects/W17/P025/replay.py" "$@"
