#!/usr/bin/env bash
set -euo pipefail
# 使用已锁定的本地 Harmonic 与 Humble 容器。所有 ROS 2 和 Gazebo 话题局限于容器回环。
image=${P103_IMAGE:-yuanling-roverlab@sha256:97caaee6e5606e736238d46df2bd0db4c1f54d85b44bb66f299016a08fdcf7b9}
mode=${1:-env}
container="allworks-p103-${EW_RUN_DIR##*.}"
docker image inspect --format '{{.Id}} {{.Architecture}} {{json .RepoDigests}}' "$image" > "$EW_RUN_DIR/image.lock"
source_mount=()
if [[ "$mode" == upstream-test ]]; then
    rev=$(git -C "$EW_REPO" rev-parse HEAD)
    source="$EW_ROOT/cache/P103/source-$rev"
    for file in test/integration/diff_drive_system.cc test/helpers/{Relay,EnvTestFixture}.hh \
        test/plugins/MockSystem.{hh,cc} test/worlds/diff_drive.sdf test/test_config.hh.in; do
        blob=$(git -C "$EW_REPO" ls-tree HEAD -- "$file" | awk '{print $3}')
        test "$blob" = "$(git -C "$EW_REPO" hash-object "$source/$file")"
        printf '%s  %s\n' "$blob" "$file"
    done > "$EW_RUN_DIR/upstream-test-blobs.txt"
    source_mount=(-v "$source:/upstream:ro")
fi

# 包装器被中断时仅回收当前隔离容器。
cleanup() {
    docker rm -f "$container" >/dev/null 2>&1 || true
}
trap cleanup EXIT
docker run --pull=never --rm --name "$container" --network none --cap-drop ALL \
    --security-opt=no-new-privileges --read-only --tmpfs /tmp:rw,exec,nosuid,size=256m \
    --cpus 3 --memory 4g --user "$(id -u):$(id -g)" --workdir /out --entrypoint /bin/bash \
    -v "$EW_LAB:/lab:ro" -v "$EW_RUN_DIR:/out:rw" "${source_mount[@]}" "$image" -ec '
      export HOME=/tmp ROS_HOME=/tmp/ros ROS_DOMAIN_ID=103 ROS_LOCALHOST_ONLY=1
      export GZ_IP=127.0.0.1 GZ_PARTITION=allworks_p103 PYTHONNOUSERSITE=1 PYTHONDONTWRITEBYTECODE=1
      source /opt/ros/humble/setup.bash
      set -u
      world=/usr/share/gz/gz-sim8/worlds/diff_drive.sdf
      sha256sum "$world" > /out/world.sha256
      case "$1" in
          env)
              gz sim --versions
              test "$ROS_DISTRO" = humble
              test -x /opt/ros/humble/lib/ros_gz_bridge/parameter_bridge
              dpkg-query -W gz-sim8-cli ros-humble-ros-gzharmonic-bridge
              /usr/bin/python3 -c "import rclpy; from rosgraph_msgs.msg import Clock; from tf2_msgs.msg import TFMessage; print(rclpy.__file__)"
              exit
              ;;
          official)
              gz sdf -k "$world"
              gz sim -s -r --iterations 150 -v 3 "$world"
              exit
              ;;
          upstream-test)
              exec bash /lab/upstream-case.sh
              ;;
          bridge) ;;
          *) exit 2 ;;
      esac
      gz sim -s -r -v 3 "$world" > /out/gazebo.log 2>&1 &
      server=$!
      model=/model/vehicle_blue
      /opt/ros/humble/lib/ros_gz_bridge/parameter_bridge \
          "/clock@rosgraph_msgs/msg/Clock[gz.msgs.Clock" \
          "$model/odometry@nav_msgs/msg/Odometry[gz.msgs.Odometry" \
          "$model/tf@tf2_msgs/msg/TFMessage[gz.msgs.Pose_V" \
          "$model/cmd_vel@geometry_msgs/msg/Twist]gz.msgs.Twist" \
          --ros-args -r "$model/tf:=/tf" > /out/bridge.log 2>&1 &
      bridge=$!
      # 正常或断言失败时都关闭本次仿真和桥接进程。
      stop_processes() {
          kill -TERM "$bridge" "$server" 2>/dev/null || true
          wait "$bridge" "$server" || true
      }
      trap stop_processes EXIT
      /usr/bin/python3 /lab/ros_probe.py
    ' bash "$mode"
