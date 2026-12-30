#!/usr/bin/env python3
"""将已校验官方 wheel 的场景素材接入固定 Git 源码运行副本。"""

import hashlib
from importlib.metadata import distribution
import json
import os
from pathlib import Path
import runpy
from xml.etree import ElementTree


TABLE = "mani_skill/utils/scene_builder/table/assets/table.glb"
PANDA = "mani_skill/assets/robots/panda/panda_v2.urdf"


def git_blob_digest(path):
    """用 Git blob 格式核对发行包文件实际字节。"""
    size = path.stat().st_size
    digest = hashlib.sha1(f"blob {size}\0".encode())
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(2**20), b""):
            digest.update(block)
    return digest.hexdigest()


def required_assets(wheel_root):
    """定位默认 Panda URDF 明示引用的网格和任务桌面。"""
    root = ElementTree.parse(wheel_root / PANDA).getroot()
    urdf_dir = (wheel_root / PANDA).parent
    meshes = {(urdf_dir / node.attrib["filename"]).resolve().relative_to(wheel_root).as_posix()
              for node in root.iter("mesh") if "filename" in node.attrib}
    return {PANDA, TABLE, *meshes}


def stage_assets(catalog, wheel_root, stage):
    """仅连接发行包内与固定源码树字节相同的素材。"""
    matched = {}
    differences = []
    for blob in catalog:
        source = wheel_root / blob.path
        target = stage / blob.path
        if not source.is_file() or (target.is_file() and not target.is_symlink()):
            continue
        if git_blob_digest(source) != blob.sha:
            differences.append(blob.path)
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        if not target.is_symlink():
            target.symlink_to(source)
        assert target.resolve() == source
        matched[blob.path] = blob.sha
    return matched, differences


def main():
    """记录素材范围，要求 PickCube 的每项必要素材在固定树中通过。"""
    root = Path(os.environ["EW_ROOT"])
    repo = Path(os.environ["EW_REPO"])
    stage = root / "cache/P107/audited-source"
    wheel_root = Path(distribution("mani-skill").locate_file("")).resolve()
    api = runpy.run_path(root / "scripts/source_checkout.py")
    revision = api["git"](repo, "rev-parse", "HEAD")
    assert api["git"](stage, "rev-parse", "HEAD") == revision
    catalog = [blob for blob in api["regular_blobs"](repo, revision)
               if blob.path.startswith("mani_skill/") and not blob.path.endswith(".py")]
    matched, differences = stage_assets(catalog, wheel_root, stage)
    required = required_assets(wheel_root)
    assert required <= matched.keys(), sorted(required - matched.keys())
    output = {"commit": revision, "matched_assets": len(matched), "other_differences": differences,
              "pick_cube_assets": {path: matched[path] for path in sorted(required)}}
    (Path(os.environ["EW_RUN_DIR"]) / "assets-bounds.json").write_text(json.dumps(output, indent=2) + "\n")
    print(f"固定树匹配 {len(matched)} 个素材，PickCube 必需项 {len(required)} 个")


if __name__ == "__main__":
    main()
