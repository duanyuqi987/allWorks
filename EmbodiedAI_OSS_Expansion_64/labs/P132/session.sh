#!/usr/bin/env bash
set -euo pipefail

prepare_namespace() {
    # 准备新的共享内存以及固定版本的只读 ROS 和 MCP 源码。
    local overlay=$1
    [[ $(readlink /proc/self/ns/net) != "$P132_HOST_NET" ]]
    [[ $(readlink /proc/self/ns/pid) != "$P132_HOST_PID" ]]
    mount -t tmpfs -o mode=1777,size=64m tmpfs /dev/shm
    ip link set lo up
    ip -brief addr > "$EW_RUN_DIR/interfaces.txt"
    test "$(ip -json link show | /usr/bin/python3 -c 'import json,sys; print(",".join(i["ifname"] for i in json.load(sys.stdin)))')" = lo
    for path in /opt/ros/humble "$EW_REPO" "$overlay"; do
        mount --bind "$path" "$path"
        mount -o remount,bind,ro "$path"
    done
    local mcp_prefix="$EW_ROOT/envs/P132/venv"
    if [[ -d "$mcp_prefix" ]]; then
        mount --bind "$mcp_prefix" "$mcp_prefix"
        mount -o remount,bind,ro "$mcp_prefix"
    fi
    {
        printf 'host net %s\nisolated net %s\n' "$P132_HOST_NET" "$(readlink /proc/self/ns/net)"
        printf 'host pid %s\nisolated pid %s\n' "$P132_HOST_PID" "$(readlink /proc/self/ns/pid)"
        findmnt -nro TARGET,FSTYPE,OPTIONS -T /dev/shm
    } > "$EW_RUN_DIR/isolation.txt"
}

load_ros() {
    # 加载系统 ROS 2 Humble 及经过校验的 rosbridge 客户端依赖。
    local overlay=$1 prefix="$1/opt/ros/humble"
    export PATH=/usr/bin:/bin:/usr/sbin:/sbin
    unset PYTHONPATH PYTHONHOME AMENT_PREFIX_PATH COLCON_PREFIX_PATH CMAKE_PREFIX_PATH LD_LIBRARY_PATH
    unset CYCLONEDDS_URI FASTRTPS_DEFAULT_PROFILES_FILE FASTDDS_DEFAULT_PROFILES_FILE ROS_DISCOVERY_SERVER
    unset HTTP_PROXY HTTPS_PROXY ALL_PROXY http_proxy https_proxy all_proxy
    mkdir -p "$EW_RUN_DIR/ros" "$EW_RUN_DIR/tmp" "$EW_RUN_DIR/cache"
    export TMPDIR="$EW_RUN_DIR/tmp" XDG_CACHE_HOME="$EW_RUN_DIR/cache" ROS_HOME="$EW_RUN_DIR/ros"
    export PYTHONNOUSERSITE=1 PYTHONDONTWRITEBYTECODE=1 ROS_DISABLE_DAEMON=1
    export ROS_LOCALHOST_ONLY=1 ROS_DOMAIN_ID=72 RMW_IMPLEMENTATION=rmw_fastrtps_cpp
    export NO_PROXY=127.0.0.1,localhost no_proxy=127.0.0.1,localhost
    set +u
    source /opt/ros/humble/setup.bash
    set -u
    export AMENT_PREFIX_PATH="$prefix${AMENT_PREFIX_PATH:+:$AMENT_PREFIX_PATH}"
    export LD_LIBRARY_PATH="$prefix/lib${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
    export PYTHONPATH="$overlay/usr/lib/python3/dist-packages:$prefix/local/lib/python3.10/dist-packages${PYTHONPATH:+:$PYTHONPATH}"
}

start_ros() {
    # 启动 rosapi、仅回环 WebSocket 桥和合成诊断消息。
    local prefix="$1/opt/ros/humble" sub="[/p132/diagnostics]" deny="[/]"
    "$prefix/lib/rosapi/rosapi_node" --ros-args -r __node:=rosapi \
        -p "topics_pub_glob:='$sub'" -p "topics_sub_glob:='$sub'" \
        > "$EW_RUN_DIR/rosapi.log" 2>&1 &
    rosapi_pid=$!
    "$prefix/lib/rosbridge_server/rosbridge_websocket" --ros-args \
        -p address:=127.0.0.1 -p port:=9090 \
        -p "topics_pub_glob:='$deny'" -p "topics_sub_glob:='$sub'" \
        -p "services_glob:='[/rosapi/*]'" -p default_call_service_timeout:=5.0 \
        > "$EW_RUN_DIR/rosbridge.log" 2>&1 &
    bridge_pid=$!
    /usr/bin/python3 "$EW_LAB/publisher.py" > "$EW_RUN_DIR/publisher.log" 2>&1 &
    publisher_pid=$!
}

stop_ros() {
    # 请求有界退出，余下进程由 PID 命名空间回收。
    local pids=("$publisher_pid" "$bridge_pid" "$rosapi_pid")
    kill "${pids[@]}" 2>/dev/null || true
    sleep 0.2
    kill -KILL "${pids[@]}" 2>/dev/null || true
    wait "${pids[@]}" 2>/dev/null || true
}

overlay="$EW_ROOT/envs/P132/ros-overlay"
prepare_namespace "$overlay"
load_ros "$overlay"
start_ros "$overlay"
trap stop_ros EXIT
/usr/bin/python3 "$EW_LAB/probe_ros.py"
ss -ltnp > "$EW_RUN_DIR/listeners.txt"
if (( $# )); then
    export PYTHONPATH="$EW_REPO:$EW_LAB"
    unset LD_LIBRARY_PATH
    "$@"
fi
