#!/usr/bin/env bash
set -euo pipefail

project=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)
root=$(cd -- "$project/../../.." && pwd -P)
repo="$root/upstream/W13/P019"
python="$root/envs/P019/$(git -C "$repo" rev-parse HEAD)/bin/python"
runner="$root/tools/run-check.sh"
test="$project/tests/test_g1_scene.py"

bash "$runner" W13 P019 official 180 -- bash -euc '
    find "$2/unitree_g1" -type f \( -name "*.xml" -o -path "*/assets/*" \) -print0 |
        LC_ALL=C sort -z | xargs -0 sha256sum > "$EW_RUN_DIR/inputs.sha256"
    exec "$1" "$3" MenagerieSceneTests.test_load_and_step
' _ "$python" "$repo" "$test"
bash "$runner" W13 P019 upstream-test 180 -- env PYTHONPATH="$repo/python/src" \
    "$python" -m pytest -p no:cacheprovider -q \
    "$repo/python/tests/test_archive.py" "$repo/python/tests/test_closure.py"
bash "$runner" W13 P019 contract 180 -- "$python" "$test"
