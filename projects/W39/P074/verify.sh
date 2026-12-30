#!/usr/bin/env bash
set -euo pipefail
case "${1:-}" in
    official|contract|upstream-test) ;;
    *) printf 'usage: %s official|contract|upstream-test\n' "$0" >&2; exit 2 ;;
esac
root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../../.." && pwd -P)
bash "$root/tools/run-check.sh" W39 P074 "$1" 360 -- bash -c '
set -euo pipefail
unset LD_LIBRARY_PATH
export OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4
export PADDLE_PDX_DISABLE_MODEL_SOURCE_CHECK=True
export PADDLE_PDX_CACHE_HOME="$EW_ROOT/cache/P074/paddlex" XDG_CACHE_HOME="$EW_ROOT/cache/P074"
export MPLCONFIGDIR="$EW_ROOT/cache/P074/matplotlib"
repo="$EW_ROOT/upstream/W39/P074"
sha=$(git -C "$repo" rev-parse HEAD)
python="$EW_ROOT/envs/P074/$sha/bin/python"
assets="$EW_ROOT/assets/P074"
if [[ "$1" == upstream-test ]]; then
    cd "$repo"
    exec "$python" -m pytest -q -p no:cacheprovider tests/ppocr/test_rec_postprocess.py
fi
for model in PP-OCRv6_tiny_det PP-OCRv6_tiny_rec; do
    folder="${model}_infer"
    if [[ ! -s "$assets/$folder/inference.pdiparams" ]]; then
        tar -xf "$assets/$folder.tar" --no-same-owner --no-same-permissions -C "$EW_RUN_DIR"
        mv -T --no-clobber "$EW_RUN_DIR/$folder" "$assets/$folder"
    fi
done
sha256sum "$assets/"{PP-OCRv6_tiny_det_infer.tar,PP-OCRv6_tiny_rec_infer.tar,general_ocr_002.png} \
    > "$EW_RUN_DIR/inputs.sha256"
exec "$python" "$EW_ROOT/projects/W39/P074/run_case.py" "$1"
' bash "$1"
