import json
from hashlib import sha256
from math import dist, isfinite
from queue import Queue
from time import monotonic, sleep

import rospy
from geometry_msgs.msg import PoseStamped
from nav_msgs.msg import Odometry
from plan_manage.msg import Bspline
from quadrotor_msgs.msg import PositionCommand
from sensor_msgs.msg import PointCloud2


ODOMETRY = "/state_ukf/odom"
POSITION_COMMAND = "/planning/pos_cmd"
TARGET_TOLERANCE_M = 0.12
STOP_SPEED_M_S = 0.15
SIMULATOR_MASS_KG = 0.98
GRAVITY_M_S2 = 9.81


def xyz(vector):
    """Return the three Cartesian components of a ROS point or vector."""
    return vector.x, vector.y, vector.z


def wait_for_connection(endpoint):
    """Wait for TCPROS negotiation before sending the one-shot goal."""
    deadline = monotonic() + 8
    while endpoint.get_num_connections() == 0 and monotonic() < deadline:
        sleep(0.05)
    assert endpoint.get_num_connections() > 0, f"no ROS connection for {endpoint.resolved_name}"


def publish_simulation_goal(origin):
    """Send one world-frame goal through the topic used by RViz."""
    publisher = rospy.Publisher("/move_base_simple/goal", PoseStamped, queue_size=1, latch=True)
    wait_for_connection(publisher)
    goal = PoseStamped()
    goal.header.frame_id = "world"
    goal.header.stamp = rospy.Time.now()
    goal.pose.position.x = origin.x + 1.25
    goal.pose.position.y = origin.y
    goal.pose.position.z = 1.0
    goal.pose.orientation.w = 1.0
    publisher.publish(goal)
    return publisher, goal


def check_spline(spline):
    """Check that the official planner published a valid cubic B-spline."""
    point_count = len(spline.pos_pts)
    assert spline.order == 3 and point_count > spline.order
    assert len(spline.knots) == point_count + spline.order + 1
    assert all(isfinite(value) for point in spline.pos_pts for value in xyz(point))
    assert all(isfinite(knot) for knot in spline.knots)
    assert all(left <= right for left, right in zip(spline.knots, spline.knots[1:]))
    duration = spline.knots[point_count] - spline.knots[spline.order]
    assert duration > 0.0
    return duration


def wait_for_terminal_command(spline, duration, goal):
    """Verify the same trajectory ID reaches the requested pose and commands zero motion."""
    terminal_time = spline.start_time + rospy.Duration.from_sec(duration)
    deadline = monotonic() + 12
    while monotonic() < deadline:
        command = rospy.wait_for_message(POSITION_COMMAND, PositionCommand, timeout=2)
        assert spline.traj_id == command.trajectory_id > 0
        assert command.trajectory_flag == PositionCommand.TRAJECTORY_STATUS_READY
        assert command.header.frame_id == "world" and all(isfinite(value) for value in xyz(command.position))
        if command.header.stamp >= terminal_time:
            assert dist(xyz(goal.pose.position), xyz(command.position)) < TARGET_TOLERANCE_M
            assert xyz(command.velocity) == xyz(command.acceleration) == (0.0, 0.0, 0.0)
            return command
    raise AssertionError("trajectory server never published the terminal command")


def wait_for_stop(command, expected_drop):
    """Observe a stationary interval at the default simulator's equilibrium pose."""
    target = xyz(command.position)
    deadline = monotonic() + 15
    stable_since = None
    while monotonic() < deadline:
        odom = rospy.wait_for_message(ODOMETRY, Odometry, timeout=2)
        feedback = xyz(odom.pose.pose.position)
        xy_error = dist(target[:2], feedback[:2])
        drop = target[2] - feedback[2]
        speed = dist((0.0, 0.0, 0.0), xyz(odom.twist.twist.linear))
        if xy_error < TARGET_TOLERANCE_M and abs(drop - expected_drop) < 0.08 and speed < STOP_SPEED_M_S:
            stable_since = monotonic() if stable_since is None else stable_since
            if monotonic() - stable_since >= 0.5:
                return odom, xy_error, drop, speed
        else:
            stable_since = None
    raise AssertionError(f"simulation did not settle: xy_error_m={xy_error:.3f} drop_m={drop:.3f} speed_m_s={speed:.3f}")


def main():
    """Exercise the published map, goal, trajectory command and simulator feedback."""
    rospy.init_node("allworks_fast_planner_probe", anonymous=True)
    cloud = rospy.wait_for_message("/map_generator/global_cloud", PointCloud2, timeout=20)
    assert cloud.width * cloud.height > 0 and cloud.header.frame_id == "world"
    local = rospy.wait_for_message("/pcl_render_node/cloud", PointCloud2, timeout=10)
    origin = rospy.wait_for_message(ODOMETRY, Odometry, timeout=12).pose.pose.position
    trajectories = Queue()
    subscription = rospy.Subscriber("/planning/bspline", Bspline, trajectories.put_nowait, queue_size=1)
    wait_for_connection(subscription)
    publisher, goal = publish_simulation_goal(origin)
    spline = trajectories.get(timeout=12)
    subscription.unregister()
    duration = check_spline(spline)
    command = wait_for_terminal_command(spline, duration, goal)
    controller_mass = rospy.get_param("/so3_control/mass")
    expected_drop = (SIMULATOR_MASS_KG - controller_mass) * GRAVITY_M_S2 / command.kx[2]
    odom, xy_error, drop, speed = wait_for_stop(command, expected_drop)
    publisher.unregister()
    feedback = xyz(odom.pose.pose.position)
    moved = dist(xyz(origin)[:2], feedback[:2])
    assert moved > 1.0, f"simulator moved only {moved:.3f} m"
    print(json.dumps({
        "global_cloud_points": cloud.width * cloud.height,
        "global_cloud_sha256": sha256(cloud.data).hexdigest(),
        "local_cloud_points": local.width * local.height,
        "goal": xyz(goal.pose.position),
        "trajectory_id": spline.traj_id,
        "bspline_control_points": len(spline.pos_pts),
        "bspline_duration_s": duration,
        "terminal_position_command": xyz(command.position),
        "terminal_odometry": feedback,
        "horizontal_displacement_m": moved,
        "final_goal_error_m": dist(xyz(goal.pose.position), feedback),
        "final_xy_error_m": xy_error,
        "final_altitude_drop_m": drop,
        "expected_altitude_drop_m": expected_drop,
        "final_speed_m_s": speed,
    }))


if __name__ == "__main__":
    main()
