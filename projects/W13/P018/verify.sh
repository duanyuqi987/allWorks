#!/usr/bin/env bash
set -euo pipefail

project=$(cd -- "$(dirname -- "$0")" && pwd -P)
root=$(cd -- "$project/../../.." && pwd -P)
repo="$root/upstream/W13/P018"
python="$root/envs/P018/$(git -C "$repo" rev-parse HEAD)/bin/python"
runner="$root/tools/run-check.sh"
export MUJOCO_PLAYGROUND_LOCAL_DIR="$root/cache/P018/local"
export XDG_CACHE_HOME="$root/cache/P018" OMP_NUM_THREADS=4

bash "$runner" W13 P018 official 330 -- bash -euc '
    git -C "$MUJOCO_PLAYGROUND_LOCAL_DIR/github.com_google-deepmind_mujoco_menagerie/HEAD" \
        rev-parse HEAD > "$EW_RUN_DIR/menagerie-commit.txt"
    exec "$1" "$2/tests/test_cpu_rollout.py" CpuRolloutTests.test_pick_cube
' _ "$python" "$project"
bash "$runner" W13 P018 upstream-test 180 -- "$python" -m pytest -p no:cacheprovider -q \
    "$repo/mujoco_playground/_src/xpu_test.py" \
    "$repo/mujoco_playground/_src/wrapper/reward_wrapper_test.py"
bash "$runner" W13 P018 contract 180 -- "$python" "$project/tests/test_cpu_rollout.py"
