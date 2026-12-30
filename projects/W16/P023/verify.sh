#!/usr/bin/env bash
set -euo pipefail
root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../../.." && pwd -P)
phase=${1:-official}
case "$phase" in
    official|contract) script=random_walk.py ;;
    upstream-test) script=upstream_demo.py ;;
    *) exit 2 ;;
esac
bash "$root/tools/run-check.sh" W16 P023 "$phase" 75 -- bash -euc '
    repo="$EW_ROOT/upstream/W16/P023"
    sha=$(git -C "$repo" rev-parse HEAD)
    unset LD_LIBRARY_PATH
    export MUJOCO_GL=egl LIBGL_ALWAYS_SOFTWARE=1
    export __EGL_VENDOR_LIBRARY_FILENAMES=/usr/share/glvnd/egl_vendor.d/50_mesa.json
    export XDG_CACHE_HOME="$EW_ROOT/cache/P023"
    sha256sum "$repo/humanoid_bench/assets/envs/h1hand_pos_walk.xml" > "$EW_RUN_DIR/inputs.sha256"
    cd "$EW_RUN_DIR"
    exec "$EW_ROOT/envs/P023/$sha/bin/python" "$EW_ROOT/projects/W16/P023/$1"
' bash "$script"
