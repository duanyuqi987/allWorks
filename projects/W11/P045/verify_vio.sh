#!/usr/bin/env bash
set -euo pipefail
root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../../.." && pwd -P)
bash "$root/tools/run-check.sh" W11 P045 official 420 -- bash -c '
set -euo pipefail
export LD_LIBRARY_PATH=/opt/ros/humble/lib OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4
source="$EW_ROOT/upstream/W11/P045"
commit=$(git -C "$source" rev-parse HEAD)
venv="$EW_ROOT/envs/P045/$commit"
name=dataset-room1_512_16
dataset="$EW_ROOT/assets/P045/$name"
example="$source/Examples/Stereo-Inertial"
settings="$example/TUM-VI.yaml"
timestamps="$example/TUM_TimeStamps/dataset-room1_512.txt"
imu="$example/TUM_IMU/dataset-room1_512.txt"
ground_truth="$dataset/mav0/mocap0/data.csv"
if [[ ! -f "$ground_truth" ]]; then
    tar -xf "$dataset.tar" --no-same-owner --no-same-permissions -C "$EW_RUN_DIR"
    test -f "$EW_RUN_DIR/$name/mav0/mocap0/data.csv"
    mv -T --no-clobber "$EW_RUN_DIR/$name" "$dataset"
fi
sha256sum "$dataset.tar" "$settings" "$timestamps" "$imu" "$venv/ORBvoc.txt" \
    > "$EW_RUN_DIR/inputs.sha256"
cd "$EW_RUN_DIR"
"$venv/source/Examples/Stereo-Inertial/stereo_inertial_tum_vi" \
    "$venv/ORBvoc.txt" "$settings" "$dataset/mav0/cam0/data" "$dataset/mav0/cam1/data" \
    "$timestamps" "$imu" room1 > "$EW_RUN_DIR/slam.log"
/usr/bin/python3 "$EW_ROOT/projects/W11/P045/vio_evaluation.py" \
    "$ground_truth" "$EW_RUN_DIR/f_room1.txt" "$timestamps" "$EW_RUN_DIR/slam.log"
'
