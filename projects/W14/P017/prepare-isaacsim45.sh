#!/usr/bin/env bash
set -euo pipefail

project="$EW_ROOT/projects/W14/P017"
runtime="$EW_ROOT/envs/P017/isaacsim45"
python=${P017_ISAACSIM_PYTHON:-/home/ps/anaconda3/envs/isaaclab/bin/python}
seed_cache=${P017_ISAACSIM_EXTENSIONS:-${XDG_DATA_HOME:-$HOME/.local/share}/ov/data/exts/v2}
asset_root=https://omniverse-content-production.s3-us-west-2.amazonaws.com/Assets/Isaac/4.5
export PIP_CONFIG_FILE=/dev/null PIP_EXTRA_INDEX_URL= PIP_CACHE_DIR="$runtime/pip-cache"

# 复用已安装的 Isaac Sim 4.5，给所有可写路径建立工作区副本。
prepare_runtime() {
    local package
    package=$("$python" -B -c 'from importlib.metadata import distribution
dist = distribution("isaacsim")
assert dist.version == "4.5.0.0"
print(dist.locate_file("isaacsim"))')
    mkdir -p "$runtime/overlay/"{apps,extscache,extsUser} "$runtime/xdg-data/ov/data/exts/v2" \
        "$runtime/cached-extensions" "$runtime/wheelhouse"
    cp -a -- "$package/apps/." "$runtime/overlay/apps/"
    for resource in exts extsDeprecated extsPhysics VERSION; do
        if [[ ! -L "$runtime/overlay/$resource" ]]; then
            ln -s -- "$package/$resource" "$runtime/overlay/$resource"
        fi
        [[ $(readlink -f -- "$runtime/overlay/$resource") == "$(readlink -f -- "$package/$resource")" ]]
    done
    if [[ ! -d "$runtime/cached-extensions/v2" ]]; then
        local staged
        staged=$(mktemp -d "$runtime/cached-extensions/stage.XXXXXX")
        cp -a --reflink=auto -- "$seed_cache/." "$staged/"
        mv -- "$staged" "$runtime/cached-extensions/v2"
    fi
}

# 只写入本项目的 Python 目录，并核对公开发行包的锁定哈希。
install_package_group() {
    local lock=$1 target=$2
    local index_args=(--index-url https://pypi.org/simple)
    if [[ ${P017_INSTALL_OFFLINE:-0} == 1 ]]; then
        index_args=(--no-index)
    fi
    "$python" -B -m pip --disable-pip-version-check install "${index_args[@]}" \
        --find-links "$runtime/wheelhouse" --no-deps --no-build-isolation --no-compile \
        --require-hashes --upgrade --target "$runtime/$target" -r "$project/$lock"
}

# 下载缺失或损坏的三个官方 USD，并在替换前检查哈希。
prepare_assets() {
    local digest relative target temporary
    while read -r digest relative; do
        target="$runtime/assets/$relative"
        if [[ -f "$target" ]] && printf '%s  %s\n' "$digest" "$target" | sha256sum --check --status; then
            continue
        fi
        [[ ${P017_INSTALL_OFFLINE:-0} != 1 ]]
        mkdir -p "$(dirname -- "$target")"
        temporary=$(mktemp "$target.download.XXXXXX")
        curl --fail --silent --show-error --retry 2 --max-time 90 "$asset_root/$relative" -o "$temporary"
        printf '%s  %s\n' "$digest" "$temporary" | sha256sum --check --status
        mv -- "$temporary" "$target"
    done < "$project/cartpole-assets.sha256"
    (cd -- "$runtime/assets" && sha256sum --check "$project/cartpole-assets.sha256")
}

prepare_runtime
install_package_group isaacsim45-requirements.lock python-v231
install_package_group isaacsim45-tests.lock python-tests
prepare_assets
