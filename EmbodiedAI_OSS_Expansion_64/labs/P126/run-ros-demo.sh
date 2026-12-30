#!/usr/bin/env bash
set -euo pipefail

set +u
source /ws/devel/setup.bash
set -u
export PATH=/usr/bin:/bin:/usr/sbin:/sbin
env --default-signal=TERM /usr/bin/roslaunch /lab/smoke.launch --screen > /evidence/launch.log 2>&1 &
launch=$!

# 退出时停止本次启动的 ROS launch 及其子节点。
cleanup() {
    kill "$launch" 2>/dev/null || true
    wait "$launch" 2>/dev/null || true
}
trap cleanup EXIT

for attempt in $(seq 1 50); do
    if rosparam get /champ_acceptance/gait/nominal_height >/dev/null 2>&1; then
        break
    fi
    kill -0 "$launch"
    sleep 0.1
done
rosparam get /champ_acceptance/gait/nominal_height
/usr/bin/python3 -B /lab/probe_ros.py
