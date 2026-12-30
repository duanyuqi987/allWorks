#!/usr/bin/env bash
set -euo pipefail

root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../../.." && pwd -P)
phase=${1:-official}
case "$phase" in official|contract) ;; *) exit 2 ;; esac
bash "$root/tools/run-check.sh" W09 P039 "$phase" 470 -- bash -euc '
  py="$EW_ROOT/envs/P039/venv-direct/bin/python"
  tools="$EW_ROOT/projects/W09/P039"
  export XFORMERS_DISABLED=1 TORCH_HOME="$EW_ROOT/cache/P039/torch"
  export HF_HUB_DISABLE_XET=1 HF_HUB_CACHE="$EW_ROOT/cache/P039/huggingface"
  original="$EW_ROOT/assets/P039/model_best_bp2.pth"
  config="$EW_ROOT/assets/P039/11-33-40"
  if [[ ! -s "$original" ]]; then
    printf "Waiting briefly for the validated official weight.\n"
    for _ in {1..85}; do
      [[ ! -s "$original" ]] || break
      sleep 2
    done
  fi
  printf "%s  %s\n" 8d7850b9dc68d1366722a02a39745704b1db41471211be6abd93ef463727e6be "$original" | sha256sum -c -
  ln -sfn -- "$original" "$config/model_best_bp2.pth"
  "$py" "$tools/headless-demo.py" "$EW_REPO/scripts/run_demo.py" \
    --left_file "$EW_REPO/assets/left.png" --right_file "$EW_REPO/assets/right.png" \
    --intrinsic_file "$EW_REPO/assets/K.txt" --ckpt_dir "$config/model_best_bp2.pth" \
    --out_dir "$EW_RUN_DIR" --scale 0.5 --valid_iters 16 --get_pc 1
  if [[ "$1" == contract ]]; then
    "$py" "$tools/check-depth.py" "$EW_RUN_DIR" "$2"
  else
    "$py" "$tools/check-depth.py" "$EW_RUN_DIR"
  fi
' bash "$phase" "${2:-}"
