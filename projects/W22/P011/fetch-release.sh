#!/usr/bin/env bash
set -euo pipefail
# 独立保存与 PyPI 发行包源码匹配的 v4.7.0 标签。
tag=refs/tags/v4.7.0
sha=f58565492ef8fe1e0080e1101d40f775919204d5
url=https://github.com/mavlink/MAVSDK.git
source_dir="$EW_ROOT/upstream/W22/P011-v4.7.0"
if [[ ! -e "$source_dir" ]]; then
    ref_dir=$(mktemp -d "$EW_ROOT/upstream/W22/.P011.fetch.XXXXXX")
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
