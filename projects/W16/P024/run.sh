#!/usr/bin/env bash
set -euo pipefail
repo="$EW_ROOT/upstream/W16/P024"
rev=$(git -C "$repo" rev-parse HEAD)
python="$EW_ROOT/envs/P024/$rev/bin/python"
export JAX_PLATFORMS=cpu OMP_NUM_THREADS=4 HF_HUB_OFFLINE=1 HF_HUB_DISABLE_IMPLICIT_TOKEN=1
export HF_HOME="$EW_ROOT/cache/P024/hf"
export LOCOMUJOCO_ROBOT_MODELS_PATH="$EW_ROOT/assets/P024/models"
unset LD_LIBRARY_PATH
if [[ ${1:-} == --upstream ]]; then
    cd "$repo"
    exec "$python" -m pytest -q -p no:cacheprovider \
        tests/test_imitation_factory_offline.py tests/test_play_trajectory_offline.py
fi
exec "$python" "$EW_ROOT/projects/W16/P024/replay.py" "$@"
