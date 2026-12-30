"""运行 Open3D 锁定版本的官方 ICP 并跳过窗口绘制。"""

from pathlib import Path
import runpy
import sys

import open3d as o3d


def main(source):
    """运行发行版源码中的数据加载、初始评估和两种配准。"""
    script = source / "examples/python/pipelines/icp_registration.py"
    render = o3d.visualization.draw
    o3d.visualization.draw = lambda *_args, **_kwargs: None
    try:
        runpy.run_path(str(script), run_name="__main__")
    finally:
        o3d.visualization.draw = render


if __name__ == "__main__":
    main(Path(sys.argv[1]))
