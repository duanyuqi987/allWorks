#!/usr/bin/env python3
"""通过真实 CUDA 扩展渲染一块人工三角形，确认 Blackwell 可以执行内核。"""

import json

import nvdiffrast
import nvdiffrast.torch as dr
import torch


vertices = torch.tensor(
    [[[-0.5, -0.5, 0.0, 1.0], [0.5, -0.5, 0.0, 1.0], [0.0, 0.5, 0.0, 1.0]]],
    device="cuda",
)
indices = torch.tensor([[0, 1, 2]], dtype=torch.int32, device="cuda")
context = dr.RasterizeCudaContext()
result, _ = dr.rasterize(context, vertices, indices, resolution=[32, 32])
torch.cuda.synchronize()

pixels = (result[0, :, :, 3] > 0).sum().item()
assert result.shape == (1, 32, 32, 4) and 0 < pixels < 1024
assert torch.isfinite(result).all().item()
print(json.dumps({
    "nvdiffrast": nvdiffrast.__version__,
    "gpu": torch.cuda.get_device_name(),
    "cuda_arch": torch.cuda.get_device_capability(),
    "triangle_pixels": pixels,
}))
