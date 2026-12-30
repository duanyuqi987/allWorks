#!/usr/bin/env bash
set -euo pipefail
# 按官方 5.0.8 标签另存一份 Ubuntu 22.04 兼容源码。
tag=refs/tags/v5.0.8
sha=e0816c957602789200ae5ba0af45217f0f2f1db4
url=https://github.com/mavlink/qgroundcontrol.git
source_dir="$EW_ROOT/upstream/W21/P010-v5.0.8"
if [[ ! -e "$source_dir" ]]; then
    ref_dir=$(mktemp -d "$EW_ROOT/upstream/W21/.P010.fetch.XXXXXX")
    git -C "$ref_dir" init -q
    git -C "$ref_dir" remote add origin "$url"
    GIT_TERMINAL_PROMPT=0 GIT_LFS_SKIP_SMUDGE=1 git -C "$ref_dir" fetch --no-tags --depth=1 origin "$tag"
    test "$(git -C "$ref_dir" rev-parse 'FETCH_HEAD^{commit}')" = "$sha"
    GIT_LFS_SKIP_SMUDGE=1 git -C "$ref_dir" checkout -q --detach "$sha"
    mv -T --no-clobber -- "$ref_dir" "$source_dir"
fi
test "$(git -C "$source_dir" remote get-url origin)" = "$url"
test "$(git -C "$source_dir" rev-parse HEAD)" = "$sha"
printf '%s\n' "$sha"
