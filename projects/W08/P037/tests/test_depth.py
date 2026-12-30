"""回归真实相对深度的形状、值域与输入边界。"""

import os
from pathlib import Path
import unittest

import cv2
import numpy as np
from depth_anything_v2.util.transform import Resize


class DepthTests(unittest.TestCase):
    """用同一输入的浮点预测和预处理几何进行验证。"""

    def test_relative_depth(self):
        """检查预测分辨率、有限值、变化范围和原版可视化。"""
        root = Path(os.environ["EW_OFFICIAL_RUN"])
        source = Path(os.environ["EW_ROOT"]) / "upstream/W08/P037/assets/examples/demo01.jpg"
        original = cv2.imread(str(source))
        depth = np.load(root / "depth_relative.npy", allow_pickle=False)
        view = cv2.imread(str(root / "prediction/demo01.png"))
        self.assertEqual(depth.shape, original.shape[:2])
        self.assertEqual(view.shape, original.shape)
        self.assertTrue(np.isfinite(depth).all())
        self.assertGreaterEqual(float(depth.min()), 0.)
        self.assertGreater(float(np.ptp(depth)), 0.1)
        print(f"shape={depth.shape}, relative_min={depth.min():.6f}, relative_max={depth.max():.6f}")

    def test_non_multiple_input_image(self):
        """非方形输入经过官方 Resize 后两个尺寸均满足 14 像素 patch 约束。"""
        resize = Resize(width=518, height=518, resize_target=False, keep_aspect_ratio=True,
                        ensure_multiple_of=14, resize_method="lower_bound")
        result = resize({"image": np.zeros((97, 173, 3), np.float32)})["image"]
        self.assertEqual(result.shape[0] % 14, 0)
        self.assertEqual(result.shape[1] % 14, 0)
        self.assertGreater(result.shape[1], result.shape[0])
