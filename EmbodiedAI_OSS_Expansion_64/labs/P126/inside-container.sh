#!/usr/bin/env bash
set -euo pipefail

export PATH=/usr/bin:/bin:/usr/sbin:/sbin PYTHONNOUSERSITE=1 PYTHONDONTWRITEBYTECODE=1
unset AMENT_PREFIX_PATH COLCON_PREFIX_PATH CMAKE_PREFIX_PATH LD_LIBRARY_PATH PYTHONPATH ROS_DISTRO ROS_VERSION
export ROS_MASTER_URI=http://127.0.0.1:11311 ROS_IP=127.0.0.1 ROS_HOME=/evidence/ros-home
mkdir -p "$ROS_HOME"
[[ $(find /sys/class/net -mindepth 1 -maxdepth 1 -printf '%f\n') == lo ]]
cd /ws

case "$1" in
    env)
        printf 'network_interfaces=lo\n'
        dpkg-query -W catkin libroscpp-dev libtf-dev liburdf-dev python3-rospy
        g++ -dumpfullversion
        /usr/bin/python3 -c 'import sys; print(sys.version)'
        ;;
    build)
        catkin_make -j 3 -DPYTHON_EXECUTABLE=/usr/bin/python3 -DCMAKE_BUILD_TYPE=Release \
            '-DCATKIN_WHITELIST_PACKAGES=champ;champ_msgs;champ_base;champ_config;champ_description' \
            quadruped_controller_node
        test -x /ws/devel/lib/champ_base/quadruped_controller_node
        ;;
    official)
        bash /lab/run-ros-demo.sh
        ;;
    offline)
        /usr/bin/python3 -B /lab/test_robot_model.py -v
        ;;
    contract)
        source_dir=/ws/src/champ_ros
        g++ -std=c++17 -O2 -I "$source_dir/champ/include/champ" -I "$source_dir/champ_config/include" \
            /lab/core_smoke.cc -o /evidence/core-smoke
        /evidence/core-smoke | tee /evidence/metrics.json
        ;;
    *) exit 2 ;;
esac
