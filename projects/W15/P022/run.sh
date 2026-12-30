#!/usr/bin/env bash
set -euo pipefail
repo="$EW_ROOT/upstream/W15/P022"
python="$EW_ROOT/envs/P022/sim2sim-cpu/bin/python"
cd "$repo"
sha256sum logs/XBot_ppo/exported/policies/policy_example.pt humanoid/scripts/sim2sim.py > "$EW_RUN_DIR/inputs.sha256"
find resources/robots/XBot/mjcf resources/robots/XBot/meshes -type f -print0 | sort -z | xargs -0 sha256sum >> "$EW_RUN_DIR/inputs.sha256"
exec "$python" "$EW_ROOT/projects/W15/P022/replay.py" "$@"
