#!/usr/bin/env bash
set -euo pipefail
export GIT_LFS_SKIP_SMUDGE=1
cache="$EW_ROOT/cache/P029"
repo="$EW_ROOT/upstream/W19/P029"
mkdir -p "$cache"
checkout() {
    local path=$1 url=$2 commit=$3 subtree=$4
    if [[ ! -d "$path/.git" ]]; then
        mkdir -p "$path"
        git -C "$path" init
        git -C "$path" remote add origin "$url"
    fi
    if [[ "$(git -C "$path" rev-parse --verify HEAD 2>/dev/null || true)" != "$commit" ]]; then
        git -C "$path" config remote.origin.promisor true
        git -C "$path" config remote.origin.partialclonefilter blob:none
        git -C "$path" sparse-checkout set --cone "$subtree"
        git -C "$path" fetch --depth=1 --filter=blob:none origin "$commit" >&2
        git -C "$path" checkout --detach "$commit" >&2
    fi
    git -C "$path" rev-parse HEAD
}
checkout "$cache/human2humanoid" https://github.com/LeCAR-Lab/human2humanoid.git \
    0f2dc40fad167236e73bbf5ecce0c0bc8830bd03 phc > "$EW_RUN_DIR/human2humanoid-commit.txt"
checkout "$cache/SMPLSim" https://github.com/ZhengyiLuo/SMPLSim.git \
    dd65a86023f3391cb7eb4e80b98d2da7eae84121 smpl_sim > "$EW_RUN_DIR/smplsim-commit.txt"
smpl_cpu="$cache/smplsim-skeleton"
if [[ ! -f "$smpl_cpu/smpl_sim/__init__.py" ]]; then
    mkdir -p "$smpl_cpu"
    git -C "$cache/SMPLSim" archive HEAD smpl_sim | tar -x -C "$smpl_cpu"
fi
python3 - "$smpl_cpu/smpl_sim/__init__.py" <<'PY'
from pathlib import Path
import sys

path = Path(sys.argv[1])
text = path.read_text()
eager = 'from . import envs as domains\n'
if text.startswith(eager):
    factory = 'def make(cfg, motions):\n'
    assert text.count(factory) == 1
    text = text.removeprefix(eager).replace(factory, factory + '    ' + eager)
    path.write_text(text)
PY
patch_file="$repo/third_party/phc_torch_utils.patch"
if [[ ! -d "$cache/phc" ]]; then
    mkdir -p "$cache/phc"
    git -C "$cache/human2humanoid" archive HEAD:phc | tar -x -C "$cache/phc"
    patch --dry-run "$cache/phc/phc/utils/torch_utils.py" < "$patch_file"
    patch "$cache/phc/phc/utils/torch_utils.py" < "$patch_file"
fi
sha256sum "$patch_file" "$cache/phc/phc/utils/torch_utils.py" "$smpl_cpu/smpl_sim/__init__.py" > "$EW_RUN_DIR/vendor-patch.sha256"
