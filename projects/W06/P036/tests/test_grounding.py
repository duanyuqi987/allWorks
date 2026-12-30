"""覆盖实际 CPU 算子、场景结果和高阈值时的空输出。"""

import json
import os
from pathlib import Path
import unittest

import torch

from groundingdino.models.GroundingDINO.ms_deform_attn import multi_scale_deformable_attn_pytorch
from groundingdino.util.inference import preprocess_caption


class GroundingTests(unittest.TestCase):
    """区分可独立运行的 CPU 算子和真实模型预测断言。"""

    def test_single_pixel_attention(self):
        """给 CPU 路径 1×1 特征，中心采样的加权结果等于原值。"""
        value = torch.tensor([[[[2.5, -1.0]]]])
        spatial = torch.tensor([[1, 1]])
        sample = torch.full((1, 1, 1, 1, 1, 2), 0.5)
        weight = torch.ones(1, 1, 1, 1, 1)
        result = multi_scale_deformable_attn_pytorch(value, spatial, sample, weight)
        torch.testing.assert_close(result, torch.tensor([[[2.5, -1.0]]]))

    def test_caption_normalization(self):
        """确保大小写和空白规范化时不重复添加结束标点。"""
        self.assertEqual(preprocess_caption(" CAT "), "cat.")
        self.assertEqual(preprocess_caption("Dog."), "dog.")

    def test_real_image_and_empty_filter(self):
        """从两次官方运行日志检查真实检测与无候选边界。"""
        good = Path(os.environ["EW_OFFICIAL_RUN"]) / "case"
        empty = Path(os.environ["EW_EMPTY_RUN"]) / "case"
        metrics = json.loads((good / "metrics.json").read_text())
        boxes = torch.tensor(metrics["boxes_cxcywh_normalized"])
        labels = metrics["phrases"]
        self.assertEqual(metrics["device"], "cpu")
        self.assertGreaterEqual(boxes.shape[0], 2)
        self.assertEqual(tuple(boxes.shape), (len(labels), 4))
        self.assertTrue(torch.isfinite(boxes).all().item())
        self.assertTrue(((boxes >= 0) & (boxes <= 1)).all().item())
        self.assertTrue((boxes[:, 2:] > 0).all().item())
        self.assertTrue(any("cat" in label for label in labels))
        self.assertTrue(any("dog" in label for label in labels))
        self.assertGreater((good / "pred.jpg").stat().st_size, 0)
        filtered = json.loads((empty / "metrics.json").read_text())
        self.assertEqual(filtered["boxes_cxcywh_normalized"], [])
        self.assertEqual(filtered["phrases"], [])
