#!/usr/bin/env bash
set -euo pipefail

phase=${1:-official}
case "$phase" in
    official|contract|upstream-test) ;;
    *) exit 2 ;;
esac
root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../../.." && pwd -P)
bash "$root/tools/run-check.sh" W34 P060 "$phase" 300 -- \
  unshare --user --map-root-user --net --kill-child bash -euc '
    python="$EW_ROOT/envs/P060/$(git -C "$EW_REPO" rev-parse HEAD)/bin/python"
    export OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 PYTHONDONTWRITEBYTECODE=1
    cd "$EW_REPO"
    if [[ "$1" == upstream-test ]]; then
      exec "$python" -m pytest -o addopts="" -p no:cacheprovider -q tests/test_drama3_chunking.py tests/test_visualization.py
    fi
    input="$EW_ROOT/runs/W33/P058/20261229T102400Z-official.Rur4qk/sample.wav"
    "$python" -m fish_speech.models.dac.inference --device cpu --input-path "$input" \
      --output-path "$EW_RUN_DIR/restored.wav" --checkpoint-path "$EW_ROOT/assets/P060/codec.pth"
    if [[ "$1" == contract ]]; then
      "$python" -m fish_speech.models.dac.inference --device cpu --input-path "$EW_RUN_DIR/restored.npy" \
        --output-path "$EW_RUN_DIR/decoded.wav" --checkpoint-path "$EW_ROOT/assets/P060/codec.pth"
    fi
    "$python" "$EW_ROOT/projects/W34/P060/codec_metrics.py" "$input" "$1"
  ' bash "$phase"
