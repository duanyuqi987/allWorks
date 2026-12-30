#!/usr/bin/env python3
"""Validate ArduCopter SITL telemetry in the workspace network namespace."""

import argparse
import json
import math
import struct
import time
from pathlib import Path

from pymavlink import mavutil


def samples(connection, disabled):
    """Read fresh baseline or GPS-disabled telemetry."""
    heartbeat = connection.wait_heartbeat(timeout=12)
    assert heartbeat is not None and heartbeat.autopilot == mavutil.mavlink.MAV_AUTOPILOT_ARDUPILOTMEGA
    connection.mav.request_data_stream_send(
        connection.target_system, connection.target_component,
        mavutil.mavlink.MAV_DATA_STREAM_ALL, 10, 1,
    )
    result = {"target_system": connection.target_system, "attitude_samples": []}
    deadline = time.monotonic() + 10
    with Path("sitl.tlog").open("wb") as stream:
        while time.monotonic() < deadline:
            item = connection.recv_match(
                type=["HEARTBEAT", "ATTITUDE", "GPS_RAW_INT", "STATUSTEXT"], blocking=True, timeout=1,
            )
            if item is None:
                continue
            stream.write(struct.pack(">Q", time.time_ns() // 1000) + item.get_msgbuf())
            if item.get_type() == "ATTITUDE" and len(result["attitude_samples"]) < 12:
                assert all(math.isfinite(getattr(item, field)) for field in ("roll", "pitch", "yaw"))
                result["attitude_samples"].append(item.time_boot_ms)
            if item.get_type() == "GPS_RAW_INT":
                result["gps_fix_best"] = max(result.get("gps_fix_best", 0), item.fix_type)
            if not disabled and len(result["attitude_samples"]) >= 10 and result.get("gps_fix_best", 0) >= 3:
                break
    return result


def main():
    """Assert live time progression and the expected GPS boundary."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gps-disabled", action="store_true")
    args = parser.parse_args()
    connection = mavutil.mavlink_connection("udpin:127.0.0.1:14550")
    try:
        result = samples(connection, args.gps_disabled)
    finally:
        connection.close()
    samples_ms = result["attitude_samples"]
    assert len(samples_ms) >= 10 and samples_ms[-1] > samples_ms[0], result
    assert (result.get("gps_fix_best", 0) >= 3) is not args.gps_disabled, result
    print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    main()
