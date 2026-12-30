#!/usr/bin/env bash
set -eo pipefail
# 启动官方单机模拟 launch 并记录规划、控制和里程计三段的软件话题。
ip link set lo up
ip link set lo multicast on
export PATH=/usr/bin:/bin:/opt/ros/humble/bin
unset LD_LIBRARY_PATH PYTHONPATH
source /opt/ros/humble/setup.bash
rev=$(git -C "$EW_REPO" rev-parse HEAD)
source "$EW_ROOT/envs/P015/$rev/install/setup.bash"
export ROS_DOMAIN_ID=83 ROS_LOCALHOST_ONLY=1 RMW_IMPLEMENTATION=rmw_cyclonedds_cpp
export ROS_LOG_DIR="$EW_RUN_DIR/ros"
cd "$EW_RUN_DIR"
launch=single_run_in_sim.launch.py
check=check-topic.py
if [[ ${EW_P015_SWARM_CHECK:-0} == 1 ]]; then
    launch=swarm.launch.py
    check=check-swarm.py
elif [[ ${EW_P015_WAYPOINT_CHECK:-0} == 1 ]]; then
    check=check-waypoints.py
fi
sha256sum "$EW_REPO/src/planner/plan_manage/launch/$launch" > inputs.sha256
ros2 launch ego_planner "$launch" "$@" > launch.log 2>&1 &
launcher=$!
trap 'kill -TERM "$launcher" 2>/dev/null || true' EXIT
/usr/bin/python3 "$EW_ROOT/projects/W28/P015/$check"
