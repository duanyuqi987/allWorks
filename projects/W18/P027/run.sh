#!/usr/bin/env bash
set -euo pipefail
repo="$EW_ROOT/upstream/W18/P027"
python="$EW_ROOT/envs/P027/sim2sim-cpu/bin/python"
ip link set lo multicast on up
export ROS_DOMAIN_ID=181 ROS_LOCALHOST_ONLY=1 ROS_LOG_DIR="$EW_RUN_DIR/ros"
export RMW_IMPLEMENTATION=rmw_fastrtps_cpp OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4
export PYGAME_HIDE_SUPPORT_PROMPT=1
set +u
source /opt/ros/humble/setup.bash
set -u
cd "$repo/sim2real"
sha256sum models/dec_loco/*/model_6600.onnx config/g1_29dof_hist.yaml \
    ../humanoidverse/data/robots/g1/scene_29dof.xml > "$EW_RUN_DIR/inputs.sha256"
exec "$python" "$EW_ROOT/projects/W18/P027/replay.py" "$@"
