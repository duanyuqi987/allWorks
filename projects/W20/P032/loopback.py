"""在独立回环网络上验收 Unitree SDK2 官方 HelloWorld 发布订阅。"""

import argparse
from contextlib import ExitStack
import os
from pathlib import Path
import re
import signal
import subprocess
import time
import unittest


def stop(process):
    """只关闭本次创建的官方示例进程。"""
    if process.poll() is None:
        process.send_signal(signal.SIGTERM)
        try:
            process.wait(timeout=3)
        except subprocess.TimeoutExpired:
            process.kill()
            process.wait(timeout=3)


def collect(binary, folder, publish):
    """按场景启动示例，记录订阅输出中的消息与时间戳。"""
    folder.mkdir()
    output = folder / "subscriber.log"
    expected = re.compile(r"^userID:(\d+), message:HelloWorld\.$", re.M)
    with ExitStack() as stack:
        sink = stack.enter_context(output.open("w"))
        subscriber = subprocess.Popen([str(binary / "test_subscriber")], stdout=sink, stderr=sink)
        stack.callback(stop, subscriber)
        if publish:
            source = stack.enter_context((folder / "publisher.log").open("w"))
            publisher = subprocess.Popen([str(binary / "test_publisher")], stdout=source, stderr=source)
            stack.callback(stop, publisher)
        deadline = time.monotonic() + (8 if publish else 3)
        while time.monotonic() < deadline:
            if subscriber.poll() is not None:
                raise RuntimeError(f"subscriber exited early: {output.read_text()}")
            messages = expected.findall(output.read_text())
            if len(messages) >= 3:
                break
            time.sleep(0.1)
    return [int(stamp) for stamp in expected.findall(output.read_text())]


def verify(binary, run, contract):
    """检查真实订阅至少三条连续消息及无发布者时的无数据行为。"""
    testcase = unittest.TestCase()
    timestamps = collect(binary, run / "publisher-present", publish=True)
    testcase.assertGreaterEqual(len(timestamps), 3)
    testcase.assertTrue(all(b > a for a, b in zip(timestamps, timestamps[1:])))
    print(f"messages={len(timestamps)}, stamps_ms={timestamps}")
    if contract:
        without_publisher = collect(binary, run / "publisher-absent", publish=False)
        testcase.assertEqual(without_publisher, [])
        print("publisher_absent_messages=0")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("binary", type=Path)
    parser.add_argument("--contract", action="store_true")
    args = parser.parse_args()
    subprocess.run(["ip", "link", "set", "lo", "up"], check=True)
    subprocess.run(["ip", "link", "set", "lo", "multicast", "on"], check=True)
    print(subprocess.check_output(["ip", "-br", "address"], text=True), flush=True)
    verify(args.binary, Path(os.environ["EW_RUN_DIR"]), args.contract)
