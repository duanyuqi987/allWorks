#!/usr/bin/env python3
"""Use the official asynchronous discovery API with loopback SITL only."""

import argparse
import asyncio
import json
import math
import time

from mavsdk.asyncio import ComponentType, Configuration, Mavsdk
from mavsdk.asyncio.plugins.telemetry import TelemetryAsync


async def verify(disconnected):
    """Read one fresh attitude sample or require a bounded no-peer result."""
    sdk = Mavsdk(Configuration.create_with_component_type(ComponentType.GROUND_STATION))
    try:
        await sdk.add_any_connection("udpin://127.0.0.1:14540")
        start = time.monotonic()
        drone = await sdk.first_autopilot(0.75 if disconnected else 15.0)
        time_taken = time.monotonic() - start
        if disconnected:
            assert drone is None and time_taken < 3.0, time_taken
            return {"discovered": False, "time_s": time_taken}
        assert drone is not None and await drone.is_connected() and await drone.has_autopilot()
        telemetry = TelemetryAsync(drone)
        await telemetry.set_rate_attitude_euler(10.0)
        attitude = await asyncio.wait_for(anext(telemetry.subscribe_attitude_euler()), timeout=10)
        angles = [attitude.roll_deg, attitude.pitch_deg, attitude.yaw_deg]
        assert all(math.isfinite(value) for value in angles), angles
        return {"discovered": True, "time_s": time_taken, "euler_deg": angles}
    finally:
        sdk.destroy()


def main():
    """Print machine-readable telemetry evidence from the selected case."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--no-peer", action="store_true")
    args = parser.parse_args()
    print(json.dumps(asyncio.run(verify(args.no_peer))))


if __name__ == "__main__":
    main()
