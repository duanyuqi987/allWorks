#!/usr/bin/env bash
set -euo pipefail
# 在无外网、无设备挂载的容器中启动上游单机仿真。
rev=$(git -C "$EW_REPO" rev-parse HEAD)
workspace="$EW_ROOT/cache/P014/$rev/catkin"
project="$EW_ROOT/projects/W28/P014"
image="${P014_ROS1_IMAGE:-allworks-p014-ros1:jammy-offline}"
mode="${1:-official}"
workspace_access=ro
if [[ "$mode" == test ]]; then workspace_access=rw; fi
run_suffix="${EW_RUN_DIR##*.}"
container="allworks-p014-sim-${run_suffix,,}"
docker image inspect --format '{{.Id}} {{json .RepoDigests}}' "$image" > "$EW_RUN_DIR/image.lock"
# 终止当前仿真容器，避免保留 ROS 后台进程。
cleanup() {
    docker rm -f "$container" >/dev/null 2>&1 || true
}
trap cleanup EXIT
docker run --pull=never --rm --name "$container" --network none --cap-drop ALL --security-opt=no-new-privileges \
    --cpus 4 --memory 5g --user "$(id -u):$(id -g)" --workdir /out --entrypoint /bin/bash \
    -v "$workspace:/ws:$workspace_access" -v "$EW_RUN_DIR:/out:rw" \
    -v "$project:/checks:ro" "$image" -ec '
      set -eo pipefail
      unset ROS_VERSION ROS_DISTRO AMENT_PREFIX_PATH CMAKE_PREFIX_PATH COLCON_PREFIX_PATH
      if [ -f /opt/ros/noetic/setup.bash ]; then source /opt/ros/noetic/setup.bash; fi
      source /ws/devel/setup.bash
      export ROS_MASTER_URI=http://127.0.0.1:11311 ROS_IP=127.0.0.1 ROS_HOME=/out/ros
      case "$1" in
          test)
              cd /ws
              catkin_make -j4 run_tests_uav_utils
              cp build/test_results/uav_utils/gtest-uav_utils-test.xml /out/
              catkin_test_results --verbose /out
              exit
              ;;
          route)
              exec bash /checks/check-kinodynamic.sh
              ;;
          official) ;;
          *) exit 2 ;;
      esac
      roslaunch plan_manage kino_replan.launch > launch.log 2>&1 &
      launcher=$!
      # 收齐 launch 日志后再退出容器。
      stop_launcher() {
          kill -INT "$launcher" 2>/dev/null || true
          wait "$launcher" || true
      }
      trap stop_launcher EXIT
      for i in {1..20}; do
          if rosparam get /rosversion >/dev/null 2>&1; then break; fi
          sleep .25
      done
      sha256sum /checks/check-ros1.py \
          /ws/src/Fast-Planner/fast_planner/plan_manage/launch/{kino_replan.launch,kino_algorithm.xml,simulator.xml} \
          > inputs.sha256
      /usr/bin/python3 /checks/check-ros1.py
      stop_launcher
      trap - EXIT
      if grep -E "ERROR: cannot launch node|process has died|REQUIRED process .* has died" launch.log; then
          exit 1
      fi
    ' bash "$mode"
