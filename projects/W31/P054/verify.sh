#!/usr/bin/env bash
set -euo pipefail

phase=${1:-official}
case "$phase" in
    official|upstream-test|contract) ;;
    *) exit 2 ;;
esac
root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../../.." && pwd -P)
bash "$root/tools/run-check.sh" W31 P054 "$phase" 100 -- \
  unshare --user --map-root-user --net --kill-child bash -euc '
    revision=$(git -C "$EW_REPO" rev-parse HEAD)
    python="$EW_ROOT/envs/P054/$revision/bin/python"
    cd "$EW_ROOT/assets/P054"
    model=sherpa-onnx-whisper-tiny.en
    sha256sum "$model"/tiny.en-{encoder.int8.onnx,decoder.int8.onnx,tokens.txt} \
        "$model"/test_wavs/{0.wav,8k.wav,trans.txt} > "$EW_RUN_DIR/inputs.sha256"
    case "$1" in
        official) exec "$python" "$EW_REPO/python-api-examples/offline-whisper-decode-files.py" ;;
        upstream-test)
            exec "$python" "$EW_REPO/python-api-examples/test-whisper-timestamps.py" \
                --encoder="$model/tiny.en-encoder.int8.onnx" --decoder="$model/tiny.en-decoder.int8.onnx" \
                --tokens="$model/tiny.en-tokens.txt" --audio="$model/test_wavs/0.wav" --provider=cpu
            ;;
        contract) exec "$python" "$EW_ROOT/projects/W31/P054/asr_contract.py" ;;
    esac
  ' bash "$phase"
