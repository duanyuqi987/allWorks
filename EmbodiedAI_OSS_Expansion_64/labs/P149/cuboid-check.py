#!/usr/bin/python3
"""核对真实 OpenSCAD MCP 输出的模型闭合性、尺寸和四张预览。"""

import json
import os
from pathlib import Path

import numpy as np
from PIL import Image
import trimesh


def load_result(run):
    """读取上游 MCP 实际响应，并把读取路径限制在本次运行。"""
    payload = json.loads((run / "metrics.json").read_text())["local_tool_result"]
    assert not payload.get("isError")
    result = json.loads(next(x["text"] for x in payload["content"] if x["type"] == "text"))
    files = [Path(result["model_file"]), *(Path(p) for p in result["preview_files"].values())]
    assert all(p.resolve().is_relative_to(run) and p.is_file() for p in files)
    return result


def main():
    """验证 2×3×4 mm 立方体相交面闭合，四视图全部可解码。"""
    run = Path(os.environ["EW_RUN_DIR"]).resolve()
    result = load_result(run)
    geometry = trimesh.load_mesh(result["model_file"])
    np.testing.assert_allclose(geometry.extents, [2.0, 3.0, 4.0], atol=1e-9, rtol=0)
    assert geometry.is_watertight and abs(geometry.volume - 24.0) <= 1e-8
    previews = {}
    for name, file in result["preview_files"].items():
        with Image.open(file) as image:
            image.load()
            assert image.format == "PNG" and min(image.size) > 0
            previews[name] = list(image.size)
    assert set(previews) == {"perspective", "front", "top", "right"}
    output = json.dumps({"extents_mm": geometry.extents.tolist(), "volume_mm3": float(geometry.volume),
                         "triangles": len(geometry.faces), "previews": previews}, ensure_ascii=False)
    (run / "geometry.json").write_text(output + "\n")
    print(output)


if __name__ == "__main__":
    main()
