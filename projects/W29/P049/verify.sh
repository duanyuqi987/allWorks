#!/usr/bin/env bash
set -euo pipefail

phase=${1:-official}
case "$phase" in
    build|official|upstream-test|contract) ;;
    *) exit 2 ;;
esac
root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../../.." && pwd -P)
bash "$root/tools/run-check.sh" W29 P049 "$phase" 210 -- bash -euc '
    revision=$(git -C "$EW_REPO" rev-parse HEAD)
    environment="$EW_ROOT/envs/P049/$revision"
    source_tree="$environment/source"
    models="$source_tree/openwakeword/resources/models"
    python="$environment/bin/python"
    if [[ "$1" == build ]]; then
        uv="$EW_ROOT/envs/tools/uv-0.9.28/bin/uv"
        export UV_CACHE_DIR="$EW_ROOT/cache/uv"
        "$uv" pip install --python "$python" --default-index https://pypi.org/simple mock==5.2.0
        "$uv" pip check --python "$python"
        "$uv" pip freeze --python "$python" > "$EW_RUN_DIR/pip-freeze.txt"
        "$python" -c "from openwakeword.utils import download_models; download_models()"
        test "$(find "$models" -type f -size +10k | wc -l)" -ge 17
        sha256sum "$models"/* > "$EW_RUN_DIR/models.sha256"
        exit 0
    fi
    sha256sum "$models"/*.onnx "$EW_REPO/tests/data/alexa_test.wav" > "$EW_RUN_DIR/inputs.sha256"
    if [[ "$1" == upstream-test ]]; then
        cd "$source_tree"
        exec unshare --user --map-root-user --net --kill-child "$python" -m pytest \
            -o addopts="" -p no:cacheprovider -q tests/test_models.py \
            -k "test_load_models_by_path or test_predict_with_different_frame_sizes"
    fi
    exec unshare --user --map-root-user --net --kill-child "$python" "$EW_ROOT/projects/W29/P049/wakeword.py"
' bash "$phase"
