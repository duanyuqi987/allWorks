#!/usr/bin/env bash
set -eo pipefail
# 在宿主 ROS 2 Humble 的独立 colcon 工作区编译官方 ROS 2 分支。
rev=$(git -C "$EW_REPO" rev-parse HEAD)
workspace="$EW_ROOT/envs/P015/$rev"
mkdir -p "$workspace/src"
if [[ ! -d "$workspace/src/course/.git" ]]; then
    git clone --no-hardlinks --no-checkout "$EW_REPO" "$workspace/src/course"
    git -C "$workspace/src/course" checkout --detach "$rev"
fi
export PATH=/usr/bin:/bin:/opt/ros/humble/bin
unset LD_LIBRARY_PATH PYTHONPATH
source /opt/ros/humble/setup.bash
cd "$workspace"
colcon --log-base "$EW_RUN_DIR/colcon" build --parallel-workers 3 --symlink-install \
    --cmake-args -DCMAKE_BUILD_TYPE=Release -DPYTHON_EXECUTABLE=/usr/bin/python3
