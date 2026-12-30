#!/usr/bin/env bash
set -euo pipefail
repo="$EW_ROOT/upstream/W15/P021"
python="$EW_ROOT/envs/P021/sim2sim-cpu/bin/python"
cd "$repo"
sha256sum "deploy/pre_train/g1/motion.pt" "deploy/deploy_mujoco/configs/g1.yaml" \
    "deploy/deploy_mujoco/deploy_mujoco.py" > "$EW_RUN_DIR/inputs.sha256"
find resources/robots/g1_description -type f -print0 | sort -z | xargs -0 sha256sum >> "$EW_RUN_DIR/inputs.sha256"
exec "$python" "$EW_ROOT/projects/W15/P021/replay.py" "$@"
