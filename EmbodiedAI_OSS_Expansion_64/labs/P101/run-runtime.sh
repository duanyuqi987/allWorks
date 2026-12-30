#!/usr/bin/env bash
set -euo pipefail

runtime="$EW_ROOT/envs/P101/isaacsim45"
python=${P101_ISAACSIM_PYTHON:-/home/ps/anaconda3/envs/isaaclab/bin/python}
overlay="$runtime/overlay"
seed_cache=${P101_ISAACSIM_EXTENSIONS:-${XDG_DATA_HOME:-$HOME/.local/share}/ov/data/exts/v2}
example=source/standalone_examples/api/isaacsim.simulation_app/hello_world.py
icd=${P101_VULKAN_ICD:-/usr/share/vulkan/icd.d/nvidia_icd.json}
[[ $(git -C "$EW_REPO" rev-parse HEAD) == ad7eb074b8a3e46ba52ab48dd655369119a9d12c ]]
test -r "$icd"

# 复用已授权的二进制和扩展，给 Kit 准备项目内的可写目录。
prepare_runtime() {
    local package resource
    package=$("$python" -B -c 'from importlib.metadata import distribution
dist = distribution("isaacsim")
assert dist.version == "4.5.0.0"
print(dist.locate_file("isaacsim"))')
    mkdir -p "$overlay/"{apps,extsUser,extscache} "$runtime"/{assets,kit,xdg-cache,xdg-data,xdg-config}
    cp -a -- "$EW_LAB/isaacsim.exp.base.python.kit" "$overlay/apps/"
    for resource in exts extsDeprecated extsPhysics VERSION; do
        if [[ ! -L "$overlay/$resource" ]]; then
            ln -s -- "$package/$resource" "$overlay/$resource"
        fi
        [[ $(readlink -f -- "$overlay/$resource") == "$(readlink -f -- "$package/$resource")" ]]
    done
    if [[ ! -d "$runtime/extensions" ]]; then
        local staged
        staged=$(mktemp -d "$runtime/extensions-stage.XXXXXX")
        cp -a --reflink=auto -- "$seed_cache/." "$staged/"
        mv -- "$staged" "$runtime/extensions"
    fi
}

prepare_runtime
export ISAAC_PATH="$overlay" EXP_PATH="$overlay/apps"
export XDG_CACHE_HOME="$runtime/xdg-cache" XDG_DATA_HOME="$runtime/xdg-data" XDG_CONFIG_HOME="$runtime/xdg-config"
export WARP_CACHE_PATH="$runtime/warp-cache" TORCH_EXTENSIONS_DIR="$runtime/torch-extensions"
export VK_DRIVER_FILES="$icd" VK_ICD_FILENAMES="$icd" PYTHONUNBUFFERED=1 OMP_NUM_THREADS=1
kit_args=(--portable-root "$runtime/kit" --ext-folder "$runtime/extensions"
    --ext-folder "$overlay/extsDeprecated" --ext-folder "$overlay/extsPhysics"
    "--/privacy/usageCollectionEnabled=false" "--/privacy/performanceCollectionEnabled=false"
    "--/persistent/isaac/asset_root/cloud=$runtime/assets" "--/persistent/isaac/asset_root/default=$runtime/assets")
cd -- "$EW_RUN_DIR"

case "$1" in
    env)
        nvidia-smi --query-gpu=name,driver_version,memory.total --format=csv,noheader
        cat -- "$overlay/VERSION"
        printf '\n'
        exec "$python" -B -c 'from importlib.metadata import version; import platform, torch
assert int(torch.arange(8, device="cuda:0").square().sum().item()) == 140
print({"python": platform.python_version(), "isaacsim": version("isaacsim"),
       "torch": torch.__version__, "cuda": torch.version.cuda, "gpu": torch.cuda.get_device_name(0)})'
        ;;
    official)
        git -C "$EW_REPO" rev-parse "HEAD:$example" > "$EW_RUN_DIR/example-blob.txt"
        git -C "$EW_REPO" show "HEAD:$example" > "$EW_RUN_DIR/hello_world.py"
        [[ $(git hash-object "$EW_RUN_DIR/hello_world.py") == "$(cat "$EW_RUN_DIR/example-blob.txt")" ]]
        "$python" -B "$EW_RUN_DIR/hello_world.py" "${kit_args[@]}"
        rg -q 'Hello World!' "$EW_RUN_DIR/stdout.log"
        ;;
    contract)
        export P101_METRICS="$EW_RUN_DIR/metrics.json"
        "$python" -B "$EW_LAB/scene.py" "${kit_args[@]}"
        test -s "$P101_METRICS"
        ;;
    upstream-test)
        export P101_METRICS="$EW_RUN_DIR/metrics.json"
        "$python" -B "$EW_LAB/native_tests.py" "${kit_args[@]}"
        test -s "$P101_METRICS"
        ;;
    *) exit 2 ;;
esac
