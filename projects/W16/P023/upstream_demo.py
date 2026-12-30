"""运行上游原版测试脚本，将显示等待限制为 32 帧。"""

import runpy
import sys

import cv2


class EndOfPreview(Exception):
    """上游界面的帧预算已用完。"""


def run_preview():
    """执行上游 CLI，保留真实仿真和图像写盘。"""
    frames = 0

    def display_frame(_window, frame):
        """校验上游送入预览的每一帧，并在边界退出。"""
        nonlocal frames
        assert frame.ndim == 3 and frame.shape[-1] == 3
        frames += 1
        if frames == 32:
            raise EndOfPreview

    cv2.imshow = display_frame
    cv2.waitKey = lambda _delay: -1
    sys.argv = ["test_env", "--env", "h1hand-walk-v0"]
    try:
        runpy.run_module("humanoid_bench.test_env", run_name="__main__")
    except EndOfPreview:
        print(f"upstream_rendered_frames={frames}")
        return
    raise AssertionError("upstream demo exited before the requested frames")


if __name__ == "__main__":
    run_preview()
