#!/usr/bin/env python3
"""复用原版视差和点云入口，取消最终的交互查看窗口。"""

from collections import defaultdict
from contextlib import ExitStack
import os
from pathlib import Path
from runpy import run_path
import sys
from types import SimpleNamespace
from typing import Any
from unittest.mock import patch

import numpy as np
import open3d as o3d
import timm
import torch
from omegaconf import DictConfig, ListConfig
from omegaconf.base import ContainerMetadata, Metadata
from omegaconf.nodes import AnyNode


class HeadlessVisualizer:
    """原案例仍写入真实点云，最后的窗口调用只做常规收尾。"""

    def create_window(self):
        return True

    def add_geometry(self, cloud):
        print(f"Prepared cloud for offline viewing: {len(cloud.points)} points")
        return True

    def get_render_option(self):
        return SimpleNamespace()

    def run(self):
        return None

    def destroy_window(self):
        return None


def main():
    """原脚本加载完整检查点，运行参数允许跳过特征网络的重复下载。"""
    entry = Path(sys.argv.pop(1)).resolve()
    sys.argv[0] = str(entry)
    create_model = timm.create_model

    def checkpoint_initialization(name, *args, **kwargs):
        if name == "edgenext_small":
            kwargs["pretrained"] = False
        return create_model(name, *args, **kwargs)

    with ExitStack() as scope:
        scope.enter_context(patch.object(o3d.visualization, "Visualizer", HeadlessVisualizer))
        safe_metadata = [
            DictConfig, ListConfig, Metadata, ContainerMetadata, AnyNode, Any,
            defaultdict, dict, list, int, np.dtype,
            (np._core.multiarray.scalar, "numpy.core.multiarray.scalar"),
            np.dtypes.Float32DType, np.dtypes.Float64DType, np.dtypes.Int64DType,
        ]
        scope.enter_context(torch.serialization.safe_globals(safe_metadata))
        if os.environ.get("P039_CHECKPOINT_ONLY") == "1":
            scope.enter_context(patch.object(timm, "create_model", checkpoint_initialization))
        run_path(str(entry), run_name="__main__")


if __name__ == "__main__":
    main()
