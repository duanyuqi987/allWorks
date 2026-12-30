#!/usr/bin/env bash
set -euo pipefail

lab=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)
root=$(cd -- "$lab/../.." && pwd -P)
python="$root/envs/P098/venv312/bin/python"
runner=(bash "$root/scripts/run-check.sh" P098)
export MUJOCO_GL=disable CUDA_VISIBLE_DEVICES='' OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1

case "${1:-official}" in
    env) exec "${runner[@]}" env 300 -- bash "$lab/setup.sh" ;;
    offline) exec "${runner[@]}" offline 30 -- bash -ec '/usr/bin/python3 -B demo.py; /usr/bin/python3 -B -m unittest -v test_demo.py' ;;
    official) exec "${runner[@]}" official 90 -- bash -ec 'exec "$1" -B control_trial.py --output "$EW_RUN_DIR"' bash "$python" ;;
    upstream-test) exec "${runner[@]}" upstream-test 90 -- "$python" -B "$lab/run_upstream_tests.py" ;;
    contract) exec "${runner[@]}" contract 90 -- "$python" -B -m unittest -v test_contract.py ;;
    *) printf '用法：bash %s {env|offline|official|upstream-test|contract}\n' "$0" >&2; exit 2 ;;
esac
