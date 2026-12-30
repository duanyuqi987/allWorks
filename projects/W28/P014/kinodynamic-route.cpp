#include <algorithm>
#include <cstdlib>
#include <iostream>
#include <memory>

#include <path_searching/kinodynamic_astar.h>

namespace {

using fast_planner::EDTEnvironment;
using fast_planner::KinodynamicAstar;

constexpr double kResolution = 0.1;

// 断言失败时打印被破坏的契约，并向测试入口返回非零退出码。
void require(bool condition, const char* message) {
    if (!condition) {
        std::cerr << message << '\n';
        std::exit(1);
    }
}

// 创建 8 × 8 × 4 m 的确定性地图，保留官方示例的体素分辨率。
void configureMap(ros::NodeHandle& node) {
    node.setParam("sdf_map/resolution", kResolution);
    node.setParam("sdf_map/map_size_x", 8.0);
    node.setParam("sdf_map/map_size_y", 8.0);
    node.setParam("sdf_map/map_size_z", 4.0);
    node.setParam("sdf_map/ground_height", -1.0);
    node.setParam("sdf_map/skip_pixel", 2);
}

// 复用 kino_algorithm.xml 的搜索参数和速度、加速度上限。
void configureSearch(ros::NodeHandle& node) {
    node.setParam("search/max_tau", 0.6);
    node.setParam("search/init_max_tau", 0.8);
    node.setParam("search/max_vel", 3.0);
    node.setParam("search/max_acc", 2.0);
    node.setParam("search/w_time", 10.0);
    node.setParam("search/horizon", 7.0);
    node.setParam("search/lambda_heu", 5.0);
    node.setParam("search/resolution_astar", kResolution);
    node.setParam("search/time_resolution", 0.8);
    node.setParam("search/allocate_num", 100000);
    node.setParam("search/check_num", 5);
}

// 检查自由路径到达目标，并逐样本核对占据与相邻步长。
void checkFreeRoute(KinodynamicAstar& search, SDFMap& map,
                    const Eigen::Vector3d& start, const Eigen::Vector3d& goal) {
    const Eigen::Vector3d zero = Eigen::Vector3d::Zero();
    int status = search.search(start, zero, zero, goal, zero, false);
    require(status == KinodynamicAstar::REACH_END, "free route did not reach its goal");
    auto path = search.getKinoTraj(0.01);
    require(path.size() > 1, "free route has too few samples");
    require((path.front() - start).norm() < 0.05, "free route missed its start");
    require((path.back() - goal).norm() < 0.05, "free route missed its goal");
    double max_step = 0.0;
    Eigen::Vector3d previous = start;
    for (const auto& point : path) {
        require(point.allFinite() && map.getInflateOccupancy(point) == 0, "route intersects occupied or invalid space");
        max_step = std::max(max_step, (point - previous).norm());
        previous = point;
    }
    require(max_step < 0.06, "route exceeds the sample step bound");
    std::cout << "free_status=REACH_END samples=" << path.size() << " max_step_m=" << max_step << '\n';
}

// 将起点周围的体素标记为占据，保留起点所在单元。
void obstructFirstExpansion(SDFMap& map, const Eigen::Vector3d& start) {
    for (int x = -5; x <= 5; ++x) {
        for (int y = -5; y <= 5; ++y) {
            for (int z = -5; z <= 5; ++z) {
                if (x != 0 || y != 0 || z != 0) {
                    map.setOccupied(start + kResolution * Eigen::Vector3d(x, y, z));
                }
            }
        }
    }
}

// 在同一起终点复跑搜索，确认占据过滤使开放队列耗尽。
void checkBlockedRoute(KinodynamicAstar& search, SDFMap& map,
                       const Eigen::Vector3d& start, const Eigen::Vector3d& goal) {
    obstructFirstExpansion(map, start);
    require(map.getInflateOccupancy(start) == 0, "blocked route starts in an occupied voxel");
    require(map.getInflateOccupancy(start + Eigen::Vector3d(0.2, 0.0, 0.0)) == 1, "obstacle was not applied");
    search.reset();
    const Eigen::Vector3d zero = Eigen::Vector3d::Zero();
    int status = search.search(start, zero, zero, goal, zero, false);
    require(status == KinodynamicAstar::NO_PATH, "blocked route did not return NO_PATH");
    std::cout << "blocked_status=NO_PATH\n";
}

}  // namespace

// 在容器内的 ROS 主节点上配置并验证上游搜索库的两种输入。
int main(int argc, char** argv) {
    ros::init(argc, argv, "allworks_fast_planner_route_check");
    ros::NodeHandle node("~");
    configureMap(node);
    configureSearch(node);
    auto map = std::make_shared<SDFMap>();
    map->initMap(node);
    auto environment = std::make_shared<EDTEnvironment>();
    environment->setMap(map);
    KinodynamicAstar search;
    search.setParam(node);
    search.setEnvironment(environment);
    search.init();
    const Eigen::Vector3d start(0.05, 0.05, 1.05);
    const Eigen::Vector3d goal(2.55, 0.05, 1.05);
    map->setOccupied(start + Eigen::Vector3d(0.0, 0.6, 0.0));
    checkFreeRoute(search, *map, start, goal);
    checkBlockedRoute(search, *map, start, goal);
}
