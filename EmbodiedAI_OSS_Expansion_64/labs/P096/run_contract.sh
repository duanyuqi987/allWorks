#!/usr/bin/env bash
set -euo pipefail

python="$EW_ROOT/envs/P096/venv312/bin/python"
"$python" -B -m unittest -v test_contract.py

package=$("$python" -I -c 'from pathlib import Path; import mujoco; print(Path(mujoco.__file__).parent)')
release=$("$python" -I -c 'import mujoco; print(mujoco.mj_versionString())')
compiler=${CXX:-g++}
"$compiler" -std=c++17 -O2 -Wall -Wextra -Werror -I"$package/include" demo.cpp \
    "$package/libmujoco.so.$release" -Wl,-rpath,"$package" -o "$EW_RUN_DIR/mujoco_cpp"
"$EW_RUN_DIR/mujoco_cpp" "$EW_LAB/models/ball.xml" | tee "$EW_RUN_DIR/cpp_metrics.json"
"$python" -B - "$EW_RUN_DIR/cpp_metrics.json" <<'PY'
import json
from pathlib import Path
import sys

from engine_trial import simulate_drop

cpp = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
trace, _ = simulate_drop(0.002)
time_s, height_m, *_ = trace[cpp["steps"] - 1]
assert abs(time_s - cpp["time_s"]) < 1e-12
assert abs(height_m - cpp["height_m"]) < 1e-12
print(f"Python/C++ at {time_s:.3f} s: |delta z|={abs(height_m - cpp['height_m']):.3e} m")
PY
