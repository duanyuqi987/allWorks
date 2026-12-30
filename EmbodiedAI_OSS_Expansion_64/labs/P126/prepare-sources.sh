#!/usr/bin/env bash
set -euo pipefail

runtime="$EW_ROOT/envs/P126"
workspace="$runtime/ros1"
source_dir="$workspace/src/champ_ros"
commit=7f7d91724dc9cae43d5c3868821f4f8b79877d1a
core=5572f50532d197c840db2fd283b84f3e1fdb4648
smoother=5950b007ed5243e07a4710b22b5c11445cab0f9a
export GIT_TERMINAL_PROMPT=0 LC_ALL=C
[[ $(git -C "$EW_REPO" rev-parse HEAD) == "$commit" ]]
[[ $(git -C "$EW_REPO" rev-parse HEAD:champ/include/champ) == "$core" ]]
mkdir -p "$source_dir" "$runtime/sources"

# 只取 Catkin 编译、ROS 配置与官方 URDF 所需的固定提交文件。
git -C "$EW_REPO" ls-tree -r "$commit" -- champ champ_base champ_msgs champ_config champ_description |
    awk -F '\t' '$1 ~ / blob / && $2 !~ /\/(maps|worlds|rviz|meshes)\// {print}' > "$EW_RUN_DIR/source-files.txt"
awk '{print $3}' "$EW_RUN_DIR/source-files.txt" | sort -u > "$EW_RUN_DIR/requested-objects.txt"
git -C "$EW_REPO" cat-file --batch-all-objects --batch-check='%(objectname)' | sort -u > "$EW_RUN_DIR/local-objects.txt"
comm -23 "$EW_RUN_DIR/requested-objects.txt" "$EW_RUN_DIR/local-objects.txt" > "$EW_RUN_DIR/missing-objects.txt"
if [[ -s "$EW_RUN_DIR/missing-objects.txt" ]]; then
    git -C "$EW_REPO" -c gc.auto=0 fetch --no-tags --no-write-fetch-head \
        --filter=blob:none --stdin origin < "$EW_RUN_DIR/missing-objects.txt"
fi

/usr/bin/python3 - "$EW_REPO" "$EW_RUN_DIR/source-files.txt" "$source_dir" <<'PY'
from pathlib import Path
from subprocess import check_output
import sys

repo, manifest, output = map(Path, sys.argv[1:])
for line in manifest.read_text().splitlines():
    record, relative = line.split("\t", 1)
    mode, kind, digest = record.split()
    dest = output / relative
    assert kind == "blob" and mode in ("100644", "100755") and dest.resolve().is_relative_to(output.resolve())
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(check_output(["git", "-C", str(repo), "cat-file", "blob", digest]))
    dest.chmod(int(mode[-3:], 8))
    assert check_output(["git", "hash-object", "--no-filters", str(dest)], text=True).strip() == digest
PY

# 在工作区边界内展开锁定的 libchamp 和上游 CMake 所需的平滑器目录。
unpack_source() {
    local archive=$1 url=$2 digest=$3 target=$4
    if [[ ! -f "$archive" ]]; then
        curl --fail --silent --show-error --retry 2 --max-time 80 "$url" -o "$archive"
    fi
    printf '%s  %s\n' "$digest" "$archive" | sha256sum --check -
    mkdir -p "$target"
    tar -xzf "$archive" --strip-components=1 -C "$target"
}

unpack_source "$runtime/sources/libchamp-$core.tar.gz" "https://codeload.github.com/chvmp/libchamp/tar.gz/$core" \
    4c3c8fe9f1b5584bf6e31ec1fac436da72bc3946d8187ca72aaac3f09eab6126 "$source_dir/champ/include/champ"
unpack_source "$runtime/sources/yocs-$smoother.tar.gz" "https://codeload.github.com/chvmp/yocs_velocity_smoother/tar.gz/$smoother" \
    eab5e8b93090210283cb5ead9af576ae5dff9594571f07a51feb9be11c0a2598 "$workspace/src/yocs_velocity_smoother"
printf 'source=%s libchamp_submodule=%s fixture_files=%s\n' "$commit" "$core" "$(wc -l < "$EW_RUN_DIR/source-files.txt")"
