#!/usr/bin/env python3
"""Exercise the upstream Crazyflie planner through its native Python bindings."""

import argparse
import json
import math

import cffirmware


def simulation(check_repeat):
    """Sample the official two-second trajectory and verify repeated-command protection."""
    planner = cffirmware.planner()
    cffirmware.plan_init(planner)
    origin = cffirmware.mkvec(0, 0, 0)
    assert cffirmware.plan_takeoff(planner, origin, 0, 1, 0, 2, 0) == 0
    if check_repeat:
        assert cffirmware.plan_takeoff(planner, origin, 0, 2, 0, 2, 0.5) != 0
    at_end = cffirmware.plan_current_goal(planner, 2)
    assert math.isclose(at_end.pos.z, 1, abs_tol=1e-5)
    assert all(abs(component) < 1e-5 for component in at_end.vel)
    return {"end_height_m": at_end.pos.z, "end_velocity_m_s": list(at_end.vel), "repeat_checked": check_repeat}


def main():
    """Emit final position and velocity as test evidence."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reject-repeat", action="store_true")
    args = parser.parse_args()
    print(json.dumps(simulation(args.reject_repeat)))


if __name__ == "__main__":
    main()
