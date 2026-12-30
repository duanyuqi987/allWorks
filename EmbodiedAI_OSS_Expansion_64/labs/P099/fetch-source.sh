#!/usr/bin/env bash
set -euo pipefail
# 在私有构建目录补齐固定提交的 Python 包及选例，保留原稀疏工作树。
sha=$(git -C "$EW_REPO" rev-parse HEAD)
source_dir="$EW_ROOT/envs/P099/source"
if [[ ! -d "$source_dir/.git" ]]; then
    git init -q "$source_dir"
    git -C "$source_dir" remote add origin https://github.com/Genesis-Embodied-AI/genesis-world.git
    git -C "$source_dir" config remote.origin.promisor true
    git -C "$source_dir" config remote.origin.partialclonefilter blob:none
fi
export GIT_LFS_SKIP_SMUDGE=1 GIT_TERMINAL_PROMPT=0
git -C "$source_dir" -c protocol.version=2 fetch --depth=1 --filter=blob:none --no-tags origin "$sha"
git -C "$source_dir" sparse-checkout init --cone
git -C "$source_dir" sparse-checkout set genesis examples/collision examples/tutorials tests
git -C "$source_dir" -c core.hooksPath=/dev/null checkout --detach "$sha"
git -C "$source_dir" status --short --branch
git -C "$source_dir" rev-parse HEAD
