#!/usr/bin/env bash
set -euo pipefail
# 从私有源码副本构建官方 ROS 1 CPU 仿真工作区。
rev=$(git -C "$EW_REPO" rev-parse HEAD)
workspace="$EW_ROOT/cache/P014/$rev/catkin"
src="$workspace/src/Fast-Planner"
image="${P014_ROS1_IMAGE:-allworks-p014-ros1:jammy-offline}"
run_suffix="${EW_RUN_DIR##*.}"
container="allworks-p014-build-${run_suffix,,}"
mkdir -p "$workspace/src"
if [[ ! -d "$src/.git" ]]; then
    git clone --no-hardlinks --no-checkout "$EW_REPO" "$src"
    git -C "$src" checkout --detach "$rev"
fi
# 示例使用独立的 quadrotor_msgs 和 map_generator 包，离屏运行无需 RViz 插件。
touch "$src/uav_simulator/Utils/multi_map_server/CATKIN_IGNORE"
touch "$src/uav_simulator/Utils/rviz_plugins/CATKIN_IGNORE"
odom_manifest="$src/uav_simulator/Utils/odom_visualization/package.xml"
planner_manifest="$src/fast_planner/plan_manage/package.xml"
# 补齐 Catkin 拓扑排序需要的消息包依赖。
if ! grep -q '<build_depend>quadrotor_msgs</build_depend>' "$odom_manifest"; then
    sed -i '/<build_depend>pose_utils<\/build_depend>/a\  <build_depend>quadrotor_msgs</build_depend>\n  <run_depend>quadrotor_msgs</run_depend>' "$odom_manifest"
fi
if ! grep -q '<depend>quadrotor_msgs</depend>' "$planner_manifest"; then
    sed -i '/^  <buildtool_depend>catkin<\/buildtool_depend>/a\  <depend>quadrotor_msgs</depend>' "$planner_manifest"
fi
git -C "$src" diff -- "$odom_manifest" "$planner_manifest" > "$EW_RUN_DIR/catkin-dependencies.patch"
header="$src/fast_planner/poly_traj/include/poly_traj/polynomial_traj.h"
# Jammy 的 Eigen 3.4 需要整数矩阵索引。
sed -i -e 's/for (double i = 3; i < order;/for (int i = 3; i < order;/' \
    -e 's/for (double j = 3; j < order;/for (int j = 3; j < order;/' "$header"
git -C "$src" diff -- "$header" > "$EW_RUN_DIR/eigen34.patch"
# Jammy 的 ROS 日志接口依赖 C++17。已转换的工作区允许没有匹配项。
{
    rg -l -0 'std=c\+\+11|CMAKE_CXX_STANDARD 14' "$src/fast_planner" "$src/uav_simulator" \
        -g CMakeLists.txt -g '!**/include/ode/**' -g '!**/build/**' || [[ "$?" -eq 1 ]]
} | xargs -0 -r sed -i -e 's/std=c++11/std=c++17/g' -e 's/CMAKE_CXX_STANDARD 14/CMAKE_CXX_STANDARD 17/g'
# Boost 不再暴露全局占位符。
for callback in fast_planner/plan_env/src/sdf_map.cpp uav_simulator/local_sensing/src/euroc.cpp \
    uav_simulator/so3_disturbance_generator/src/so3_disturbance_generator.cpp; do
    sed -i -E 's/(, )_([12])/\1boost::placeholders::_\2/g' "$src/$callback"
done
# uav_utils 仅提供头文件。测试目标链接实际声明的 Catkin 依赖。
test_cmake="$src/uav_simulator/Utils/uav_utils/CMakeLists.txt"
sed -i 's/\${PROJECT_NAME}-test \${PROJECT_NAME})/${PROJECT_NAME}-test ${catkin_LIBRARIES})/' "$test_cmake"
git -C "$src" diff -- "$test_cmake" > "$EW_RUN_DIR/uav-utils-jammy.patch"
git -C "$src" diff > "$EW_RUN_DIR/jammy-compat.patch"
docker image inspect --format '{{.Id}} {{json .RepoDigests}}' "$image" > "$EW_RUN_DIR/image.lock"
# 必须只清理当前脚本创建的孤立容器。
cleanup() {
    docker rm -f "$container" >/dev/null 2>&1 || true
}
trap cleanup EXIT
docker run --pull=never --rm --name "$container" --network none --cap-drop ALL --security-opt=no-new-privileges \
    --cpus 4 --memory 10g --user "$(id -u):$(id -g)" --workdir /ws --entrypoint /bin/bash \
    -v "$workspace:/ws:rw" "$image" -ec '
      unset ROS_VERSION ROS_DISTRO AMENT_PREFIX_PATH CMAKE_PREFIX_PATH COLCON_PREFIX_PATH
      if [ -f /opt/ros/noetic/setup.bash ]; then source /opt/ros/noetic/setup.bash; fi
      command -v catkin_make
      catkin_make -j4 -DCMAKE_BUILD_TYPE=Release -DCMAKE_CXX_STANDARD=17 -DPYTHON_EXECUTABLE=/usr/bin/python3
      test -x devel/lib/plan_manage/fast_planner_node
    '
