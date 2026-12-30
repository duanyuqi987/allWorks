"""检查实际掩膜 RLE 和短序列 ID 贯通。"""

import json
import os
from pathlib import Path
import unittest

import numpy as np
from pycocotools import mask
import torch
from sam2.utils.transforms import SAM2Transforms


class PromptTests(unittest.TestCase):
    """覆盖图像和视频两条上游提示分支。"""

    def test_image_masks(self):
        """官方推理的 RLE 解码回原图，并有真实非空前景。"""
        directory = Path(os.environ["EW_IMAGE_RUN"])
        entry = directory / "outputs/grounded_sam2_local_demo/grounded_sam2_local_image_demo_results.json"
        record = json.loads(entry.read_text())
        self.assertEqual(record["box_format"], "xyxy")
        self.assertGreaterEqual(len(record["annotations"]), 1)
        for item in record["annotations"]:
            decoded = mask.decode(item["segmentation"])
            self.assertEqual(decoded.shape, (record["img_height"], record["img_width"]))
            self.assertGreater(int(decoded.sum()), 0)
            self.assertTrue(np.isfinite(item["bbox"]).all())

    def test_tracking_id(self):
        """六个连续帧都应保留首帧创建的对象及有效掩膜。"""
        run = Path(os.environ["EW_VIDEO_RUN"])
        record = json.loads((run / "tracking.json").read_text())
        self.assertEqual([item["frame"] for item in record["frames"]], list(range(6)))
        self.assertTrue(all(item["ids"] == [1] and item["areas_px"][0] > 0
                            for item in record["frames"]))

    def test_coordinate_transform(self):
        """非方形原图中点和边界经变换后落在网络尺度。"""
        transform = SAM2Transforms(resolution=1024, mask_threshold=0.0)
        corners = torch.tensor([[[0., 0.], [320., 180.]]])
        result = transform.transform_coords(corners, normalize=True, orig_hw=(180, 320))
        torch.testing.assert_close(result, torch.tensor([[[0., 0.], [1024., 1024.]]]))
