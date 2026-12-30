#!/usr/bin/env bash
set -euo pipefail

phase=$1
project="$EW_ROOT/projects/W14/P017"
python=${P017_ISAACSIM_PYTHON:-/home/ps/anaconda3/envs/isaaclab/bin/python}
runtime="$EW_ROOT/envs/P017/isaacsim45"
commit=5c2ec81cb17532d32f7922dd7fcaae40d123b71a
[[ $(git -C "$EW_REPO" rev-parse HEAD) == "$commit" ]]

export ISAAC_PATH="$runtime/overlay" EXP_PATH="$runtime/overlay/apps"
export XDG_CACHE_HOME="$runtime/xdg-cache" XDG_DATA_HOME="$runtime/xdg-data" XDG_CONFIG_HOME="$runtime/xdg-config"
export WARP_CACHE_PATH="$runtime/warp-cache" TORCH_EXTENSIONS_DIR="$runtime/torch-extensions"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
export PYTHONPATH="$runtime/python-v231:$EW_REPO/source/isaaclab:$EW_REPO/source/isaaclab_assets:$EW_REPO/source/isaaclab_tasks:$EW_REPO/source/isaaclab_rl:$EW_REPO/source/isaaclab_mimic"
icd=${P017_VULKAN_ICD:-/usr/share/vulkan/icd.d/nvidia_icd.json}
test -r "$icd"
export VK_DRIVER_FILES="$icd" VK_ICD_FILENAMES="$icd"

if [[ "$phase" == env ]]; then
    (cd -- "$runtime/assets" && sha256sum --check "$project/cartpole-assets.sha256")
    exec "$python" -B -c '
import json
from importlib.metadata import version
import platform
import torch

assert version("isaacsim") == "4.5.0.0"
assert version("rsl-rl-lib") == "3.0.1"
assert version("gymnasium") == "1.2.0"
assert version("flatdict") == "4.0.1"
assert int(torch.arange(8, device="cuda:0").square().sum().item()) == 140
print(json.dumps({"python": platform.python_version(), "torch": torch.__version__, "cuda": torch.version.cuda,
                  "gpu": torch.cuda.get_device_name(0), "isaacsim": version("isaacsim"),
                  "compute_capability": torch.cuda.get_device_capability(0), "warp": version("warp-lang"),
                  "flatdict": version("flatdict"), "rsl_rl": version("rsl-rl-lib"), "gymnasium": version("gymnasium")}))
'
fi

# 在本项目目录准备原版 headless experience，防止 Kit 通过相对路径写入上游。
app="$runtime/isaaclab-runtime"
mkdir -p "$app/apps"
if [[ ! -L "$app/source" ]]; then
    ln -s -- "$EW_REPO/source" "$app/source"
fi
cp -a -- "$EW_REPO/apps/isaacsim_4_5" "$app/apps/"
experience="$app/apps/isaacsim_4_5/isaaclab.python.headless.kit"
kit_args=(--portable-root "$runtime/kit" --ext-folder "$runtime/cached-extensions/v2"
    --ext-folder "$runtime/xdg-data/ov/data/exts/v2" --ext-folder "$runtime/overlay/extsDeprecated"
    "--/privacy/usageCollectionEnabled=false" "--/privacy/performanceCollectionEnabled=false"
    "--/persistent/isaac/asset_root/cloud=$runtime/assets" "--/persistent/isaac/asset_root/default=$runtime/assets")
cd -- "$EW_RUN_DIR"

if [[ "$phase" == official ]]; then
    "$python" -B "$EW_REPO/scripts/reinforcement_learning/rsl_rl/train.py" \
        --task Isaac-Cartpole-v0 --num_envs 2 --headless --device cuda:0 --max_iterations 1 --seed 42 \
        --logger tensorboard --experience "$experience" --kit_args="${kit_args[*]}"
    exec "$python" -B "$project/training_metrics.py" "$EW_RUN_DIR"
fi

if [[ "$phase" == contract ]]; then
    run_id=$2
    [[ "$run_id" =~ ^[0-9]{8}T[0-9]{6}Z-official\.[A-Za-z0-9]{6}$ ]]
    official="$EW_ROOT/runs/W14/P017/$run_id"
    [[ $(cat -- "$official/exit-code.txt") == 0 && $(cat -- "$official/commit.txt") == "$commit" ]]
    for replay in first second; do
        "$python" -B "$project/checkpoint_replay.py" --official-run "$official" \
            --output "$EW_RUN_DIR/$replay.json" --headless --device cuda:0 \
            --experience "$experience" --kit_args="${kit_args[*]}"
        test -s "$EW_RUN_DIR/$replay.json"
    done
    exec "$python" -B "$project/replay_metrics.py" "$EW_RUN_DIR"
fi

if [[ "$phase" == upstream-test ]]; then
    export PYTEST_DISABLE_PLUGIN_AUTOLOAD=1
    export PYTHONPATH="$runtime/python-tests:$PYTHONPATH"
    "$python" -B - "$EW_REPO" "$EW_RUN_DIR" "${kit_args[@]}" <<'PY'
from pathlib import Path
import sys
import pytest

repo, run = map(Path, sys.argv[1:3])
sys.argv = [sys.argv[0], *sys.argv[3:]]
selection = repo / "source/isaaclab/test/sim/test_simulation_context.py"
raise SystemExit(pytest.main(["-q", "-c", str(repo / "pytest.ini"), "-p", "no:cacheprovider",
                              "--junitxml", str(run / "junit.xml"), str(selection)]))
PY
    test -s "$EW_RUN_DIR/junit.xml"
fi
