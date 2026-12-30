#!/usr/bin/env bash
set -euo pipefail
root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../../.." && pwd -P)
bash "$root/tools/run-check.sh" W33 P059 upstream-test 130 -- \
  unshare --user --map-root-user --net --kill-child bash -euc '
    python="$EW_ROOT/envs/P059/$(git -C "$EW_REPO" rev-parse HEAD)/bin/python"
    export OMP_NUM_THREADS=4
    mkdir "$EW_RUN_DIR/source"
    git -C "$EW_REPO" archive HEAD | tar -x -C "$EW_RUN_DIR/source"
    local_patch="$EW_ROOT/projects/W33/P059/custom-stft-compat.patch"
    sha256sum "$local_patch" > "$EW_RUN_DIR/inputs.sha256"
    patch -p1 -d "$EW_RUN_DIR/source" < "$local_patch"
    export PYTHONPATH="$EW_RUN_DIR/source"
    "$python" -c "import kokoro.custom_stft; print(kokoro.custom_stft.__file__)"
    exec "$python" -m pytest --noconftest --import-mode=importlib -o addopts="" -p no:cacheprovider -q \
        "$EW_RUN_DIR/source/tests/test_custom_stft.py"
  '
