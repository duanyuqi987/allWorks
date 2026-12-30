#!/usr/bin/env bash
set -euo pipefail

project=$(cd -- "$(dirname -- "$0")" && pwd -P)
root=$(cd -- "$project/../../.." && pwd -P)
repo="$root/upstream/W20/P032"
build="$root/envs/P032/$(git -C "$repo" rev-parse HEAD)/build"
runner="$root/tools/run-check.sh"
# 使用与 SDK 同包的 CycloneDDS 两个库，避免加载宿主 ROS 的同名 C 库。
unset CYCLONEDDS_URI LD_LIBRARY_PATH

bash "$runner" W20 P032 official 45 -- unshare --user --map-root-user --net --kill-child \
    /usr/bin/python3 "$project/loopback.py" "$build/bin"
bash "$runner" W20 P032 contract 45 -- unshare --user --map-root-user --net --kill-child \
    /usr/bin/python3 "$project/loopback.py" "$build/bin" --contract
