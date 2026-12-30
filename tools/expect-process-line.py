#!/usr/bin/python3
"""观察官方常驻示例的一条预期事件，再关闭本进程启动的进程组。"""

import argparse
import os
import signal
import subprocess
import sys


def verify_event(process, marker):
    """将原始合并日志留给记录器，从中确认运行事件。"""
    for line in process.stdout:
        print(line, end="", flush=True)
        if marker in line:
            return
    raise ValueError(f"expected output not observed: {marker}")


def stop(process):
    """限时关停日志对应的示例，清理本次创建的子进程。"""
    if process.poll() is not None:
        return
    os.killpg(process.pid, signal.SIGINT)
    try:
        process.wait(timeout=5)
    except subprocess.TimeoutExpired:
        os.killpg(process.pid, signal.SIGKILL)
        process.wait(timeout=5)


def main():
    """执行官方命令直到观察到指定运行里程碑。"""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("marker")
    parser.add_argument("command", nargs=argparse.REMAINDER)
    args = parser.parse_args()
    if not args.command:
        parser.error("a command is required")
    with subprocess.Popen(args.command, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                          text=True, start_new_session=True) as process:
        try:
            verify_event(process, args.marker)
        finally:
            stop(process)
    print("official event observed and local process stopped", flush=True)


if __name__ == "__main__":
    sys.exit(main())
