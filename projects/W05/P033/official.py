"""以显式文件清单执行 OpenCV 棋盘标定官方例程。"""

import argparse
import glob
from pathlib import Path
import runpy
import sys

import cv2


def main():
    """调用上游 main，省略顶层窗口清理并把调试图写到本次运行目录。"""
    parser = argparse.ArgumentParser()
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--images")
    args = parser.parse_args()
    pattern = args.images or str(args.source / "samples/data/left??.jpg")
    images = sorted(glob.glob(pattern))
    if not images:
        parser.error(f"no calibration images matched: {pattern}")

    script = args.source / "samples/python/calibrate.py"
    cv2.setNumThreads(1)
    sys.path.insert(0, str(script.parent))
    sys.argv = [str(script), "-w", "9", "-h", "6", "--threads", "1",
                "--debug", str(args.output), *images]
    runpy.run_path(str(script))["main"]()


if __name__ == "__main__":
    main()
