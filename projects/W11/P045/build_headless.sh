#!/usr/bin/env bash
set -euo pipefail
: "${EW_ROOT:?}" "${EW_RUN_DIR:?}"
checked="$EW_ROOT/upstream/W11/P045"
commit=$(git -C "$checked" rev-parse HEAD)
venv="$EW_ROOT/envs/P045/$commit"
case "${1:-rgbd}" in
    rgbd) entry=Examples/RGB-D/rgbd_tum.cc ;;
    vio) entry=Examples/Stereo-Inertial/stereo_inertial_tum_vi.cc ;;
    *) printf 'usage: %s [rgbd|vio]\n' "$0" >&2; exit 2;;
esac
name=${entry##*/}
target="${name%.cc}"
git -C "$checked" show "$commit:$entry" > "$EW_RUN_DIR/$name.original"
/usr/bin/python3 - "$EW_RUN_DIR/$name.original" "$venv/source/$entry" "$target" <<'PY'
from pathlib import Path
import sys

baseline, target = map(Path, sys.argv[1:3])
original = baseline.read_text()
pattern = {
    "rgbd_tum": "ORB_SLAM3::System::RGBD,true);",
    "stereo_inertial_tum_vi": "ORB_SLAM3::System::IMU_STEREO, true, 0, file_name);",
}[sys.argv[3]]
assert original.count(pattern) == 1
target.write_text(original.replace(pattern, pattern.replace("true", "false")))
PY
diff -u "$EW_RUN_DIR/$name.original" "$venv/source/$entry" \
    > "$EW_RUN_DIR/disable-viewer.diff" || [[ $? == 1 ]]
export LD_LIBRARY_PATH="/opt/ros/humble/lib"
/usr/bin/cmake --build "$venv/build" --target "$target" --parallel 4
