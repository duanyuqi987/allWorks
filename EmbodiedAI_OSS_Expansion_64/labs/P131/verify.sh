#!/usr/bin/env bash
set -euo pipefail
root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../.." && pwd -P)
phase=${1:-official}
case "$phase" in
  env|official|upstream-test|contract|offline) ;;
  *) exit 2 ;;
esac
bash "$root/scripts/run-check.sh" P131 "$phase" 240 -- env CUDA_VISIBLE_DEVICES= \
  OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PROTOCOL_BUFFERS_PYTHON_IMPLEMENTATION=python bash -euc '
    py="$EW_ROOT/envs/P131/conda-overlay/bin/python"
    cd "$EW_REPO"
    case "$1" in
      env)
        "$py" -c "import torch, pytest, onnxscript._framework_apis.torch_2_11; from importlib.metadata import version; from rsl_rl.runners import OnPolicyRunner; assert not torch.cuda.is_available(); print(version(\"rsl-rl-lib\"), torch.__version__, version(\"onnxscript\"), OnPolicyRunner.__module__)"
        "$py" -m pip freeze > "$EW_RUN_DIR/pip-freeze.txt"
        ;;
      official)
        "$py" -m pytest -q -p no:cacheprovider --junitxml="$EW_RUN_DIR/learn.xml" \
            tests/runners/test_on_policy_runner.py::TestLearnLoop
        ;;
      upstream-test)
        "$py" -m pytest -q -p no:cacheprovider --junitxml="$EW_RUN_DIR/pytest.xml" tests
        ;;
      offline)
        "$py" -m pytest -q -p no:cacheprovider --junitxml="$EW_RUN_DIR/storage.xml" \
            tests/storage/test_rollout_storage.py
        ;;
      contract)
        "$py" "$EW_LAB/learn-case.py"
        ;;
    esac
  ' bash "$phase"
