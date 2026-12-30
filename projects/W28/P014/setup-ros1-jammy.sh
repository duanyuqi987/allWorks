#!/usr/bin/env bash
set -euo pipefail
# 利用工作站本地的签名索引解析 ROS 1 依赖，再离线构建工作镜像。
project="$EW_ROOT/projects/W28/P014"
apt_source="$EW_ROOT/cache/P014/apt-plan"
image="${P014_ROS1_IMAGE:-allworks-p014-ros1:jammy-offline}"
base=allworks-p014-ros1:jammy-pruned
/usr/bin/python3 "$project/prepare-jammy-indexes.py"
docker build --progress plain --pull=false --network none --build-context "p014_apt=$apt_source" \
    --target pruned --tag "$base" --file "$project/Dockerfile.jammy-offline" "$project"
docker run --pull=never --rm --network none --cap-drop ALL --entrypoint /bin/bash \
    -v "$apt_source:/apt:ro" "$base" -ec '
      apt-get --print-uris --download-only -o Dir::State::Lists=/apt/lists \
          -o Dir::Etc::SourceList=/apt/ubuntu.list -o Dir::Etc::SourceParts=- \
          install -y --no-install-recommends ros-core-dev libnlopt-cxx-dev \
          libpcl-ros-dev libcv-bridge-dev libimage-transport-dev libtf-dev libtf2-eigen-dev \
          libroslib-dev librviz-dev libdynamic-reconfigure-config-init-mutex-dev \
          libnodeletlib-tools python3-geometry-msgs python3-nav-msgs python3-sensor-msgs
    ' > "$EW_RUN_DIR/apt-plan.txt"
/usr/bin/python3 "$project/fetch-jammy-packages.py" "$EW_RUN_DIR/apt-plan.txt"
docker build --progress plain --pull=false --network none --build-context "p014_apt=$apt_source" \
    --tag "$image" --file "$project/Dockerfile.jammy-offline" "$project"
docker image inspect --format '{{.Id}} {{json .RepoDigests}}' "$image" > "$EW_RUN_DIR/image.lock"
docker run --pull=never --rm --network none --cap-drop ALL --security-opt=no-new-privileges \
    --cpus 1 --memory 400m --entrypoint /bin/bash "$image" -ec '
      unset ROS_VERSION ROS_DISTRO AMENT_PREFIX_PATH CMAKE_PREFIX_PATH COLCON_PREFIX_PATH
      export ROS_MASTER_URI=http://127.0.0.1:11311 ROS_IP=127.0.0.1 ROS_HOME=/tmp/p014-ros-core
      /usr/bin/python3 -c "from geometry_msgs.msg import PoseStamped; from nav_msgs.msg import Odometry; from sensor_msgs.msg import PointCloud2"
      dpkg-query -W libnodeletlib-tools python3-geometry-msgs python3-nav-msgs python3-sensor-msgs
      /usr/bin/python3 -c "from roslib.packages import find_node; assert find_node(\"nodelet\", \"nodelet\")"
      rosversion roscpp
      roscore > /tmp/p014-roscore.log 2>&1 &
      master=$!
      trap "kill -TERM \"$master\" 2>/dev/null || true" EXIT
      for i in {1..20}; do
          if rosparam get /rosversion 2>/dev/null; then exit 0; fi
          sleep .25
      done
      cat /tmp/p014-roscore.log >&2
      exit 1
    '
