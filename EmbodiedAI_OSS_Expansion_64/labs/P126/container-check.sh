#!/usr/bin/env bash
set -euo pipefail

phase=$1
image=sha256:ddc4b6907c9451bc943b45a8b5fcf616f6c0abb7aeccac2270ed3edad0c0dbe8
workspace="$EW_ROOT/envs/P126/ros1"
mkdir -p "$workspace"

# 仿真容器仅挂载本项目输入及输出，ROS master 只监听容器回环。
mode=readonly
if [[ "$phase" == build ]]; then
    mode=rw
fi
mount_args=(--mount "type=bind,src=$workspace,dst=/ws"
    --mount "type=bind,src=$EW_LAB,dst=/lab,readonly"
    --mount "type=bind,src=$EW_RUN_DIR,dst=/evidence")
if [[ "$mode" == readonly ]]; then
    mount_args[1]="${mount_args[1]},readonly"
fi
docker image inspect "$image" --format '{{.Id}}' > "$EW_RUN_DIR/image-id.txt"
exec docker run --rm --network none --cap-drop ALL --security-opt=no-new-privileges \
    --user "$(id -u):$(id -g)" "${mount_args[@]}" --entrypoint /bin/bash "$image" \
    /lab/inside-container.sh "$phase"
