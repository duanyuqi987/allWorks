#!/usr/bin/env bash
set -euo pipefail
assets="$EW_ROOT/assets/P024"
dataset_rev=75479db3e07a86a4477982ca8a706b8a45828974
/usr/bin/python3 "$EW_ROOT/projects/W16/P024/fetch_models.py"
mkdir -p "$assets/default/mocap/UnitreeH1"
sample_path="$assets/default/mocap/UnitreeH1/squat.npz"
if [[ ! -s "$sample_path" ]]; then
    curl -fsSL --retry 2 --retry-all-errors --max-time 120 \
        "https://huggingface.co/datasets/robfiras/loco-mujoco-datasets/resolve/$dataset_rev/DefaultDatasets/mocap/UnitreeH1/squat.npz" \
        -o "$EW_RUN_DIR/squat.npz"
    /usr/bin/python3 -m zipfile --test "$EW_RUN_DIR/squat.npz"
    mv -n "$EW_RUN_DIR/squat.npz" "$sample_path"
fi
cd "$assets"
cat "$EW_RUN_DIR/models.sha256" > "$EW_RUN_DIR/inputs.sha256"
sha256sum "default/mocap/UnitreeH1/squat.npz" >> "$EW_RUN_DIR/inputs.sha256"
