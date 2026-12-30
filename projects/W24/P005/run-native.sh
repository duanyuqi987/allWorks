#!/usr/bin/env bash
set -euo pipefail
# 用原版共享库运行上游算例对应的有限 CPU 验收。
rev=$(git -C "$EW_REPO" rev-parse HEAD)
src="$EW_ROOT/cache/P005/$rev"
install="$EW_ROOT/envs/P005/$rev"
cd "$EW_RUN_DIR"
export PYTHONPATH="$src/build"
sha256sum "$src"/build/_cffirmware*.so > inputs.sha256
"$install/bin/python" "$EW_ROOT/projects/W24/P005/planner-sim.py" "$@"
