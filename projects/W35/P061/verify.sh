#!/usr/bin/env bash
set -euo pipefail
phase=${1:-official}
case "$phase" in
    official|contract|upstream-test) ;;
    *) exit 2 ;;
esac
root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../../.." && pwd -P)
bash "$root/tools/run-check.sh" W35 P061 "$phase" 220 -- \
  unshare --user --map-root-user --net --kill-child bash -euc '
    python="$EW_ROOT/envs/P061/$(git -C "$EW_REPO" rev-parse HEAD)/bin/python"
    export HF_HUB_OFFLINE=1 OMP_NUM_THREADS=4
    if [[ "$1" == upstream-test ]]; then
      exec "$python" -m pytest --noconftest --import-mode=importlib -o addopts="" -p no:cacheprovider -q \
          "$EW_REPO/moshi/moshi/modules/conv_test.py" -k "streaming"
    fi
    cd "$EW_RUN_DIR"
    sha256sum "$EW_ROOT/assets/P061/tokenizer-e351c8d8-checkpoint125.safetensors" \
      "$EW_ROOT/runs/W33/P058/20261229T102400Z-official.Rur4qk/sample.wav" > "$EW_RUN_DIR/inputs.sha256"
    exec "$python" "$EW_ROOT/projects/W35/P061/mimi_case.py"
  ' bash "$phase"
