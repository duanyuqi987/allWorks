#!/usr/bin/env bash
set -euo pipefail
phase=${1:-official}
case "$phase" in
    official|contract|upstream-test) ;;
    *) exit 2 ;;
esac
root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../../.." && pwd -P)
bash "$root/tools/run-check.sh" W33 P059 "$phase" 120 -- \
  unshare --user --map-root-user --net --kill-child bash -euc '
    python="$EW_ROOT/envs/P059/$(git -C "$EW_REPO" rev-parse HEAD)/bin/python"
    export HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 OMP_NUM_THREADS=4
    if [[ "$1" == upstream-test ]]; then
      exec "$python" -m pytest --noconftest --import-mode=importlib -o addopts="" -p no:cacheprovider -q \
          "$EW_REPO/tests/test_custom_stft.py" -k "reconstruction or batch_processing or different_window_sizes"
    fi
    sha256sum "$EW_ROOT/assets/P059/config.json" "$EW_ROOT/assets/P059/kokoro-v1_0.pth" \
      "$EW_ROOT/assets/P059/voices/af_heart.pt" > "$EW_RUN_DIR/inputs.sha256"
    exec "$python" "$EW_ROOT/projects/W33/P059/tts_case.py"
  ' bash "$phase"
