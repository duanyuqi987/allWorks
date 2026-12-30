#!/usr/bin/env bash
set -euo pipefail
# 另取作者在 README 中发布的 ROS 2 分支，保留 ROS 1 初始版本。
ref=refs/heads/ros2_version
sha=23a8d5a191711dd65633df689bd00f55d4dea8f9
url=https://github.com/ZJU-FAST-Lab/ego-planner-swarm.git
source_dir="$EW_ROOT/upstream/W28/P015-ros2"
if [[ ! -e "$source_dir" ]]; then
    ref_dir=$(mktemp -d "$EW_ROOT/upstream/W28/.P015.fetch.XXXXXX")
    git -C "$ref_dir" init -q
    git -C "$ref_dir" remote add origin "$url"
    GIT_TERMINAL_PROMPT=0 GIT_LFS_SKIP_SMUDGE=1 git -C "$ref_dir" fetch --no-tags --depth=1 origin "$ref"
    test "$(git -C "$ref_dir" rev-parse 'FETCH_HEAD^{commit}')" = "$sha"
    GIT_LFS_SKIP_SMUDGE=1 git -C "$ref_dir" checkout -q --detach "$sha"
    mv -T --no-clobber -- "$ref_dir" "$source_dir"
fi
test "$(git -C "$source_dir" remote get-url origin)" = "$url"
test "$(git -C "$source_dir" rev-parse HEAD)" = "$sha"
printf '%s\n' "$sha"
