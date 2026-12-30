"""对真实样例的运行结果和缺失输入做回归。"""

import os
from pathlib import Path
import re
import subprocess
import sys
import unittest

import numpy as np

PROJECT = Path(__file__).resolve().parents[1]
SOURCE = Path(os.environ["EW_ROOT"]) / "upstream/W05/P033"
RUN = Path(os.environ["EW_OFFICIAL_RUN"])


class CalibrationTests(unittest.TestCase):
    """检验官方脚本的数值与 headless 入口的错误返回。"""

    def test_official_fit(self):
        """检查有效帧、内参、像素误差和调试产物。"""
        self.assertEqual((RUN / "exit-code.txt").read_text().strip(), "0")
        output = (RUN / "stdout.log").read_text()
        frames = len(re.findall(r"\.\.\. OK$", output, re.MULTILINE))
        self.assertGreaterEqual(frames, 3)
        rms = float(re.search(r"^RMS: (\S+)", output, re.MULTILINE)[1])
        self.assertTrue(np.isfinite(rms))
        self.assertGreaterEqual(rms, 0)
        self.assertLess(rms, 1.0)
        matrix = output.split("camera matrix:", 1)[1].split("distortion coefficients:", 1)[0]
        intrinsic = np.fromstring(re.sub(r"[\[\]]", "", matrix), sep=" ").reshape(3, 3)
        self.assertTrue(np.isfinite(intrinsic).all())
        self.assertGreater(intrinsic[0, 0], 0)
        self.assertGreater(intrinsic[1, 1], 0)
        np.testing.assert_allclose(intrinsic[2], [0, 0, 1])
        debug_images = list((RUN / "debug").glob("*_undistorted.png"))
        self.assertGreaterEqual(sum(p.stat().st_size > 0 for p in debug_images), frames)
        print(f"frames={frames}, rms_px={rms:.9f}, fx={intrinsic[0,0]}, fy={intrinsic[1,1]}")

    def test_missing_input(self):
        """确认不存在的图像模式给出诊断和非零退出码。"""
        result = subprocess.run(
            [sys.executable, str(PROJECT / "official.py"), str(SOURCE),
             str(RUN / "unused"), "--images", str(RUN / "absent/*.jpg")],
            capture_output=True, text=True, timeout=20,
        )
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn("no calibration images matched", result.stderr)
