#!/usr/bin/env python3
"""将固定源码的离屏示例、CPU 测试和相关文件补齐到独立缓存。"""

import hashlib
import json
import os
from pathlib import Path
import runpy
import subprocess


REVISION = "788fd0afb009ad48558ff1e51243cb92a1573c73"
REMOTE = "https://github.com/haosulab/SAPIEN.git"
PATHS = {
    ".gitmodules", "setup.py", "LICENSE",
    "python/py_package/example/offscreen.py",
    "python/py_package/wrapper/scene.py", "python/py_package/wrapper/actor_builder.py",
    "python/py_package/wrapper/articulation_builder.py", "python/py_package/wrapper/urdf_loader.py",
    "unittest/common.py", "unittest/test_actor.py", "unittest/test_sapien/test_scene.py",
    "unittest/test_sapien/test_math.py", "unittest/test_sapien/test_entity.py",
    "unittest/test_physx/__init__.py", "unittest/test_physx/test_system.py",
    "unittest/test_physx/test_articulation.py", "unittest/test_physx/test_material.py",
}


def fill_cache(api, cache, entries):
    """仅下载固定树中尚未缓存的精确 Git 对象。"""
    git = api["git"]
    if not (cache / ".git").is_dir():
        cache.mkdir(parents=True, exist_ok=True)
        git(cache, "init", "--template=")
        git(cache, "remote", "add", "origin", REMOTE)
        git(cache, "config", "remote.origin.promisor", "true")
        git(cache, "config", "remote.origin.partialclonefilter", "blob:none")
    known = set(git(cache, "cat-file", "--batch-all-objects", "--batch-check=%(objectname)").splitlines())
    missing = [blob.sha for blob in entries if blob.sha not in known]
    if missing:
        api["fetch_blobs"](cache, missing)


def export_files(cache, entries):
    """核对 Git blob 后写出原始内容及完整清单。"""
    manifest = []
    for blob in entries:
        data = subprocess.check_output(["git", "-C", str(cache), "cat-file", "blob", blob.sha])
        assert hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest() == blob.sha
        path = cache / blob.path
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
        manifest.append({"path": blob.path, "blob": blob.sha, "size": len(data)})
    return manifest


def main():
    """保持登记源码工作树原样，并把导出证据写到本次运行目录。"""
    root = Path(os.environ["EW_ROOT"])
    repo = Path(os.environ["EW_REPO"])
    cache = root / "cache/P106/audited-source"
    api = runpy.run_path(root / "scripts/source_checkout.py")
    if api["git"](repo, "rev-parse", "HEAD") != REVISION:
        raise SystemExit("固定源码提交不匹配")
    entries = [blob for blob in api["regular_blobs"](repo, REVISION) if blob.path in PATHS]
    if {item.path for item in entries} != PATHS:
        raise SystemExit("固定源码树缺少所需文件")
    fill_cache(api, cache, entries)
    output = json.dumps({"commit": REVISION, "files": export_files(cache, entries)}, indent=2)
    (Path(os.environ["EW_RUN_DIR"]) / "source-blobs.json").write_text(output + "\n", encoding="utf-8")
    print(output)


if __name__ == "__main__":
    main()
