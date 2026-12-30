"""用官方生成的米制浮点阵列和 EXIF 读入路径执行回归。"""

import os
from pathlib import Path
import unittest

from depth_pro import load_rgb
import numpy as np


class MetricDepthTests(unittest.TestCase):
    """验证实际输出的数据形状、数值范围及输入错误。"""

    def test_metric_prediction(self):
        """原图与米制输出一一对应，深度有限且大于零。"""
        base = Path(os.environ["EW_OFFICIAL_RUN"])
        source = Path(os.environ["EW_ROOT"]) / "upstream/W08/P038/data/example.jpg"
        image, _metadata, _focal_length = load_rgb(source)
        with np.load(base / "predictions/example.npz", allow_pickle=False) as file:
            depth = file["depth"]
            self.assertEqual(depth.shape, image.shape[:2])
            self.assertTrue(np.isfinite(depth).all())
            self.assertGreater(float(depth.min()), 0)
            self.assertGreater(float(np.ptp(depth)), 0.1)
            print(f"shape={depth.shape}, min_m={depth.min():.6f}, max_m={depth.max():.6f}")

    def test_missing_image(self):
        """缺少图像时，官方加载接口应保留可诊断异常。"""
        path = Path(os.environ["EW_RUN_DIR"]) / "no_such_image.jpg"
        with self.assertRaises(FileNotFoundError):
            load_rgb(path)
