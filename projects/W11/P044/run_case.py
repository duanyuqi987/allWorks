"""核对 DINOv3 本地 Hub 的 ViT-S/16 CPU 特征接口。"""

import argparse
import json
import os
from pathlib import Path

import torch
import torch.nn.functional as functional


def check_input_boundaries(model):
    """验证步幅向下取整与错误通道返回。"""
    trailing_row = model.forward_features(torch.zeros(1, 3, 223, 224))
    assert trailing_row["x_norm_patchtokens"].shape == (1, 182, 384)
    try:
        model(torch.zeros(1, 1, 224, 224))
    except RuntimeError as error:
        assert "3 channels" in str(error)
        return {"unaligned_patches": 182, "single_channel_rejected": True}
    raise AssertionError("incorrect input channel count was accepted")


def check_features(model):
    """校验类令牌、位置令牌、特征有限值及近邻排序。"""
    image_a = torch.rand(1, 3, 224, 224)
    image_b = torch.rand_like(image_a)
    images = torch.cat((image_a, image_b))
    features = model.forward_features(images)
    embedding = features["x_norm_clstoken"]
    assert embedding.shape == (2, 384)
    assert features["x_norm_patchtokens"].shape == (2, 196, 384)
    assert features["x_storage_tokens"].shape == (2, 4, 384)
    assert torch.isfinite(embedding).all() and torch.isfinite(features["x_norm_patchtokens"]).all()
    cosines = functional.cosine_similarity(embedding[0:1], embedding)
    torch.testing.assert_close(cosines[0], torch.ones_like(cosines[0]))
    assert cosines[1] <= cosines[0] + torch.finfo(cosines.dtype).eps
    torch.testing.assert_close(model(images), embedding)
    return {"class_shape": list(embedding.shape), "patch_shape": [2, 196, 384],
            "storage_token_count": 4, "cosine": cosines.tolist()}


def main():
    """在固定随机种子下输出数据约定和非法输入实测结果。"""
    parser = argparse.ArgumentParser()
    parser.add_argument("--weights", type=Path, help="已授权、官方 PyTorch 权重文件")
    args = parser.parse_args()
    repo = Path(os.environ["EW_ROOT"], "upstream/W11/P044")
    torch.set_num_threads(4)
    torch.manual_seed(42)
    options = {"pretrained": False}
    if args.weights:
        options = {"pretrained": True, "weights": str(args.weights.resolve(strict=True))}
    model = torch.hub.load(str(repo), "dinov3_vits16", source="local", **options).eval()
    with torch.inference_mode():
        report = check_features(model)
        report.update(check_input_boundaries(model))
    report.update(device="cpu", pretrained=bool(args.weights), seed=42)
    content = json.dumps(report, indent=2)
    Path(os.environ["EW_RUN_DIR"], "metrics.json").write_text(content + "\n")
    print(content)


if __name__ == "__main__":
    main()
