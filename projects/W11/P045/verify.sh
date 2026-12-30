#!/usr/bin/env bash
set -euo pipefail
case "${1:-}" in
  official|contract|upstream-test) ;;
  *) printf 'usage: %s official|contract|upstream-test\n' "$0" >&2; exit 2;;
esac
root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../../.." && pwd -P)
bash "$root/tools/run-check.sh" W11 P045 "$1" 300 -- bash -c '
set -euo pipefail
export LD_LIBRARY_PATH=/opt/ros/humble/lib OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4
source="$EW_ROOT/upstream/W11/P045"
commit=$(git -C "$source" rev-parse HEAD)
venv="$EW_ROOT/envs/P045/$commit"
binary="$venv/source/Examples/RGB-D/rgbd_tum"
setup="$source/Examples/RGB-D/TUM1.yaml"
name=rgbd_dataset_freiburg1_xyz
dataset="$EW_ROOT/assets/P045/$name"
timeline="$EW_ROOT/projects/W11/P045/trajectory.py"
if [[ "$1" == upstream-test ]]; then
    code=0
    "$binary" > "$EW_RUN_DIR/missing-args.log" 2>&1 || code=$?
    [[ "$code" == 1 ]]
    rg -F "Usage: ./rgbd_tum" "$EW_RUN_DIR/missing-args.log"
    printf "rgbd_tum rejected wrong argument count with code %s\n" "$code"
    exit 0
fi
if [[ ! -f "$dataset/rgb.txt" || ! -f "$dataset/depth.txt" || ! -f "$dataset/groundtruth.txt" ]]; then
    tar -xzf "$dataset.tgz" --no-same-owner --no-same-permissions -C "$EW_RUN_DIR"
    mv -T --no-clobber "$EW_RUN_DIR/$name" "$dataset"
fi
sha256sum "$dataset.tgz" "$setup" "$venv/ORBvoc.txt" > "$EW_RUN_DIR/inputs.sha256"
/usr/bin/python3 "$timeline" prepare "$dataset" "$EW_RUN_DIR"
cd "$EW_RUN_DIR"
"$binary" "$venv/ORBvoc.txt" "$setup" "$dataset" "$EW_RUN_DIR/association.txt"
/usr/bin/python3 "$timeline" evaluate "$dataset" "$EW_RUN_DIR"
' bash "$1"
