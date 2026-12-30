#!/usr/bin/env bash
set -euo pipefail

isolate() {
    # 使用私有共享内存，核对只有回环接口。
    [[ $(readlink /proc/self/ns/net) != "$P133_HOST_NET" ]]
    [[ $(readlink /proc/self/ns/pid) != "$P133_HOST_PID" ]]
    mount -t tmpfs -o mode=1777,size=64m tmpfs /dev/shm
    ip link set lo up
    [[ $(ip -o link show | wc -l) == 1 ]]
    ip -brief addr > "$EW_RUN_DIR/interfaces.txt"
    {
        printf 'host net %s\nisolated net %s\n' "$P133_HOST_NET" "$(readlink /proc/self/ns/net)"
        printf 'host pid %s\nisolated pid %s\n' "$P133_HOST_PID" "$(readlink /proc/self/ns/pid)"
        findmnt -nro TARGET,FSTYPE,OPTIONS -T /dev/shm
    } > "$EW_RUN_DIR/isolation.txt"
    paths=(/opt/ros/humble "$EW_REPO")
    [[ ! -d "$EW_ROOT/envs/P133/venv" ]] || paths+=("$EW_ROOT/envs/P133/venv")
    for path in "${paths[@]}"; do
        mount --bind "$path" "$path"
        mount -o remount,bind,ro "$path"
    done
}

load_ros() {
    # 只从系统 Humble 加载 ROS 2，并关闭可选的远程追踪。
    export PATH=/usr/bin:/bin:/usr/sbin:/sbin
    unset PYTHONPATH PYTHONHOME AMENT_PREFIX_PATH COLCON_PREFIX_PATH CMAKE_PREFIX_PATH
    unset LD_LIBRARY_PATH ROS_DISTRO ROS_VERSION ROS_PYTHON_VERSION ROS_DISCOVERY_SERVER
    unset CYCLONEDDS_URI FASTRTPS_DEFAULT_PROFILES_FILE FASTDDS_DEFAULT_PROFILES_FILE
    unset OPENAI_API_KEY ANTHROPIC_API_KEY AZURE_OPENAI_API_KEY LANGCHAIN_API_KEY LANGSMITH_API_KEY
    mkdir -p "$EW_RUN_DIR/ros" "$EW_RUN_DIR/tmp" "$EW_RUN_DIR/cache"
    export ROS_HOME="$EW_RUN_DIR/ros" TMPDIR="$EW_RUN_DIR/tmp" XDG_CACHE_HOME="$EW_RUN_DIR/cache"
    export PYTHONNOUSERSITE=1 PYTHONDONTWRITEBYTECODE=1 PYTEST_DISABLE_PLUGIN_AUTOLOAD=1
    export ROS_DOMAIN_ID=73 ROS_LOCALHOST_ONLY=1 RMW_IMPLEMENTATION=rmw_fastrtps_cpp
    export LANGSMITH_TRACING=false LANGCHAIN_TRACING_V2=false
    set +u
    source /opt/ros/humble/setup.bash
    set -u
    export PYTHONPATH="$EW_REPO/src:$EW_REPO:$EW_LAB${PYTHONPATH:+:$PYTHONPATH}"
}

stop_publisher() {
    # 私有 PID 命名空间回收未在短等待内退出的进程。
    kill "$sensor_pid" 2>/dev/null || true
    sleep 0.2
    kill -KILL "$sensor_pid" 2>/dev/null || true
    wait "$sensor_pid" 2>/dev/null || true
}

isolate
load_ros
/usr/bin/python3 "$EW_LAB/publisher.py" > "$EW_RUN_DIR/publisher.log" 2>&1 &
sensor_pid=$!
trap stop_publisher EXIT
timeout --signal=INT 12s ros2 topic echo /p133/temperature --once > "$EW_RUN_DIR/ros-sample.yaml"
if (( $# )); then
    "$@"
fi
