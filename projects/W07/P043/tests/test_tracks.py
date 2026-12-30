"""检查锁定 CoTracker 案例的网格和采样边界。"""

import os
from pathlib import Path
import unittest

import numpy as np
import torch
from cotracker.models.core.model_utils import bilinear_sampler


class TrackingTests(unittest.TestCase):
    """覆盖离线轨迹结果及采样器离开图像时的契约。"""

    def test_query_anchor_and_track_tensor(self):
        """首帧应锚定查询点且标为可见，坐标保持有限。"""
        root = Path(os.environ["EW_OFFICIAL_RUN"])
        with np.load(root / "tracks.npz") as result:
            xy, visible = result["xy"], result["visible"]
            self.assertEqual(xy.shape, (1, 16, 36, 2))
            self.assertEqual(visible.shape[:3], (1, 16, 36))
            self.assertTrue(np.isfinite(xy).all())
            self.assertTrue(visible[:, 0].all())
            np.testing.assert_allclose(xy[:, 0], result["query_xy"], rtol=0, atol=1e-4)

    def test_outside_image_bilinear_sampler(self):
        """零填充模式下，完全在图像外的采样返回零。"""
        image = torch.ones(1, 1, 3, 3)
        coordinates = torch.tensor([[[[-50.0, -50.0]]]])
        result = bilinear_sampler(image, coordinates, padding_mode="zeros")
        torch.testing.assert_close(result, torch.zeros_like(result))
