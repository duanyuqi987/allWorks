#!/usr/bin/env bash
set -euo pipefail
root="$EW_ROOT"
repo="$root/upstream/W20/P031"
python="$root/envs/P031/replay-cpu/bin/python"
source="$root/cache/P031/source"
script="$root/projects/W20/P031/replay_service.py"
export PYTHONNOUSERSITE=1 OMP_NUM_THREADS=3 OPENBLAS_NUM_THREADS=3
if [[ ${1:-} == --upstream ]]; then
    cd "$repo"
    export PYTHONPATH="$repo"
    exec "$python" -m pytest --noconftest -o addopts='' -p no:cacheprovider -q \
        tests/gr00t/eval/test_horizon_contract.py tests/gr00t/utils/test_initial_actions_safety.py
fi
if [[ ${1:-} != --inside ]]; then
    if [[ ! -f "$source/.cpu-replay-ready" ]]; then
        mkdir -p "$source"
        git -C "$repo" archive HEAD gr00t | tar -x -C "$source"
        "$python" - "$source" <<'PY'
from pathlib import Path
import sys

root = Path(sys.argv[1])
init = root / 'gr00t/policy/__init__.py'
server = root / 'gr00t/eval/run_gr00t_server.py'
eager = 'from gr00t.policy.gr00t_policy import Gr00tPolicy\n'
lazy = '''
def __getattr__(name):
    if name == "Gr00tPolicy":
        from .gr00t_policy import Gr00tPolicy
        return Gr00tPolicy
    raise AttributeError(name)
'''
content = init.read_text()
assert content.count('from .gr00t_policy import Gr00tPolicy\n') == 1
init.write_text(content.replace('from .gr00t_policy import Gr00tPolicy\n', '') + lazy)
content = server.read_text()
case = '    if config.model_path is not None:\n'
assert content.count(eager) == content.count(case) == 1
server.write_text(content.replace(eager, '').replace(case, case + '        ' + eager))
PY
        touch "$source/.cpu-replay-ready"
    fi
    exec unshare --user --map-root-user --net bash "$0" --inside "$@"
fi
shift
ip link set lo up
export PYTHONPATH="$source"
"$python" "$script" --server > "$EW_RUN_DIR/server.log" 2>&1 &
server_pid=$!
trap 'kill "$server_pid" 2>/dev/null || true' EXIT
"$python" "$script" "$@"
wait "$server_pid"
