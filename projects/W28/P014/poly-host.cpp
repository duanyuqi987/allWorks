/* Verify upstream Fast-Planner polynomial motion on the host. */
#include <cmath>
#include <cstdlib>
#include <iostream>

#include "poly_traj/polynomial_traj.h"

namespace {

// Stop and name the exact invariant when a trajectory departs from the fixture.
void require(bool condition, const char* message) {
    if (!condition) {
        std::cerr << message << '\n';
        std::exit(1);
    }
}

}  // namespace

int main() {
    Eigen::Matrix<double, 3, 3> waypoints;
    waypoints << 0.0, 0.0, 0.0,
                 1.0, 0.5, 0.1,
                 2.0, 1.0, 0.0;
    const Eigen::Vector2d durations(2.0, 3.0);
    const Eigen::Vector3d zero = Eigen::Vector3d::Zero();
    auto trajectory = minSnapTraj(waypoints, zero, zero, zero, zero, durations);
    trajectory.init();
    const double duration = trajectory.getTimeSum();
    require(std::abs(duration - durations.sum()) < 1e-10, "duration mismatch");
    require((trajectory.evaluate(0.0) - waypoints.row(0).transpose()).norm() < 1e-9, "start position mismatch");
    require((trajectory.evaluate(2.0) - waypoints.row(1).transpose()).norm() < 1e-9, "middle position mismatch");
    require((trajectory.evaluate(duration) - waypoints.row(2).transpose()).norm() < 1e-9, "end position mismatch");

    const double velocity_mismatch = (trajectory.evaluateVel(1.9998) - trajectory.evaluateVel(2.0002)).norm();
    const double acceleration_mismatch = (trajectory.evaluateAcc(1.9998) - trajectory.evaluateAcc(2.0002)).norm();
    require(velocity_mismatch < 0.001 && acceleration_mismatch < 0.001, "knot continuity mismatch");
    require(trajectory.evaluateVel(duration).norm() < 1e-9, "terminal speed mismatch");
    require(trajectory.evaluateAcc(duration).norm() < 1e-9, "terminal acceleration mismatch");
    const double jerk = trajectory.getJerk();
    require(std::isfinite(jerk) && jerk > 0.0, "integrated jerk mismatch");

    std::cout << "duration_s=" << duration << " waypoint_count=3 knot_delta_v=" << velocity_mismatch
              << " knot_delta_a=" << acceleration_mismatch << " integrated_jerk=" << jerk << '\n';
}
