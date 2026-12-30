"""在独立缓存中补齐 Bullet 上游碰撞测试的固定源码。"""

import json
import os
from pathlib import Path
import runpy


PATHS = ("VERSION", "LICENSE.txt", "src/LinearMath/", "src/BulletCollision/", "test/collision/", "test/gtest-1.7.0/")


def initialize_test_checkout(origin, source, git):
    """复用已核验的本地 Git 对象，之后只在缓存检出目录补取缺失对象。"""
    source.mkdir(parents=True, exist_ok=True)
    if not (source / ".git").is_dir():
        git(source, "init", "--template=")
    source_objects = (origin / git(origin, "rev-parse", "--git-path", "objects")).resolve()
    alternate = source / ".git/objects/info/alternates"
    if alternate.is_file() and alternate.read_text().strip() != str(source_objects):
        raise RuntimeError("缓存已引用另一个 Git 对象库")
    alternate.write_text(f"{source_objects}\n")
    git(source, "config", "remote.origin.url", "https://github.com/bulletphysics/bullet3.git")
    git(source, "config", "remote.origin.promisor", "true")
    git(source, "config", "remote.origin.partialclonefilter", "blob:none")


def checkout_collision_sources(source, revision, git, fetch_blobs):
    """依上游 Git 树获取测试所需文件，稀疏检出后验证提交和工作树。"""
    tree = git(source, "ls-tree", "-r", "-z", revision, "--", *PATHS).rstrip("\0").split("\0")
    object_ids = {entry.split("\t", 1)[0].split()[2] for entry in tree if entry}
    known = set(git(source, "cat-file", "--batch-all-objects", "--batch-check=%(objectname)").splitlines())
    needed = sorted(object_ids - known)
    for start in range(0, len(needed), 30):
        fetch_blobs(source, needed[start:start + 30])
        print(f"补齐 Git 对象 {min(start + 30, len(needed))}/{len(needed)}", flush=True)
    git(source, "sparse-checkout", "set", "--no-cone", "--stdin", stdin="".join(f"/{path}\n" for path in PATHS))
    git(source, "checkout", "--detach", revision, seconds=80)
    if git(source, "rev-parse", "HEAD") != revision or git(source, "status", "--porcelain"):
        raise RuntimeError("碰撞测试缓存工作树与固定版本不符")
    return len(tree)


def main():
    """读取正式工作树提交，补齐碰撞测试源码并记录校验范围。"""
    root = Path(os.environ["EW_ROOT"])
    origin = Path(os.environ["EW_REPO"])
    run = Path(os.environ["EW_RUN_DIR"])
    helpers = runpy.run_path(root / "scripts/source_checkout.py")
    git = helpers["git"]
    revision = git(origin, "rev-parse", "HEAD")
    source = root / "cache/P105" / f"collision-source-{revision}"
    initialize_test_checkout(origin, source, git)
    count = checkout_collision_sources(source, revision, git, helpers["fetch_blobs"])
    provenance = {"commit": revision, "source": str(source.relative_to(root)),
                  "tracked_files": count, "scopes": PATHS}
    (run / "collision-source.json").write_text(json.dumps(provenance, indent=2) + "\n")
    print(json.dumps(provenance))


if __name__ == "__main__":
    main()
