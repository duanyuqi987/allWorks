#!/usr/bin/env bash
set -euo pipefail
# 链接已编译的上游地图与搜索库，配置只通过容器内的 ROS 主节点提供。
src=/ws/src/Fast-Planner/fast_planner
read -r -a include_flags <<< "$(pkg-config --cflags roscpp opencv4 pcl_common-1.12 eigen3)"
read -r -a libraries <<< "$(pkg-config --libs roscpp opencv4 pcl_common-1.12 cv_bridge message_filters)"
g++ -std=c++17 -O2 -I"$src/path_searching/include" -I"$src/plan_env/include" \
    "${include_flags[@]}" /checks/kinodynamic-route.cpp -L/ws/devel/lib \
    -lpath_searching -lplan_env "${libraries[@]}" -o ./kinodynamic-route
sha256sum /checks/kinodynamic-route.cpp /ws/devel/lib/{libpath_searching.so,libplan_env.so} > inputs.sha256
roscore > roscore.log 2>&1 &
master=$!
# 结束本次独立测试的 ROS 主节点。
stop_master() {
    kill -INT "$master" 2>/dev/null || true
    wait "$master" || true
}
trap stop_master EXIT
for i in {1..20}; do
    if rosparam get /rosversion >/dev/null 2>&1; then
        ./kinodynamic-route
        exit
    fi
    sleep .25
done
cat roscore.log >&2
exit 1
