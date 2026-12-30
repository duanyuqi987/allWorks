#!/usr/bin/env python3
"""Verify basic read-only MSP messages from the INAV SITL entry point."""

import argparse
import functools
import json
import operator
import socket
import time


def read_exact(sock, length):
    """Read a complete portion of the MSP stream or fail on early EOF."""
    data = bytearray()
    while len(data) < length:
        packet = sock.recv(length - len(data))
        if not packet:
            raise EOFError("SITL link closed")
        data.extend(packet)
    return bytes(data)


def exchange(sock, command):
    """Exchange one read-only MSP v1 request including its XOR checksum."""
    sock.sendall(b"$M<" + bytes((0, command, command)))
    header = read_exact(sock, 5)
    assert header[:2] == b"$M" and header[4] == command, header
    payload = read_exact(sock, header[3] + 1)
    crc = functools.reduce(operator.xor, header[3:] + payload, 0)
    assert crc == 0, (crc, header, payload)
    return header[2:3], payload[:-1]


def connect():
    """Wait for the local SITL process to start listening."""
    for _ in range(24):
        try:
            return socket.create_connection(("127.0.0.1", 5761), timeout=4)
        except ConnectionRefusedError:
            time.sleep(0.25)
    raise RuntimeError("SITL did not expose its TCP link")


def main():
    """Check firmware identity and an unsupported read-only message number."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--negative", action="store_true")
    args = parser.parse_args()
    with connect() as sock:
        response, variant = exchange(sock, 2)
        assert response == b">" and variant == b"INAV", (response, variant)
        response, version = exchange(sock, 3)
        assert response == b">" and len(version) == 3, (response, version)
        if args.negative:
            response, _ = exchange(sock, 0)
            assert response == b"!", response
    print(json.dumps({"variant": variant.decode(), "version": list(version), "negative_checked": args.negative}))


if __name__ == "__main__":
    main()
