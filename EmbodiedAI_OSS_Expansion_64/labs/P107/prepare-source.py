#!/usr/bin/env python3
"""从固定 Git 提交提取 ManiSkill Python 包和测试到项目缓存。"""

import hashlib
import json
import os
from pathlib import Path
import runpy
import subprocess


REVISION = "62ff3a5896b4d5b4cf0ac4c8d79afe600c9404a3"
REMOTE = "https://github.com/mani-skill/ManiSkill.git"
ROOT_FILES = {"LICENSE", "LICENSE-3RD-PARTY", "README.md", "setup.py", "pyproject.toml"}
GUIDES = {
    "docs/source/user_guide/getting_started/quickstart.md",
    "docs/source/user_guide/demos/scripts.md",
}


def uses_source(path):
    """选出包的 Python 文件、文本配置和原测试源码。"""
    suffix = Path(path).suffix
    return (path in ROOT_FILES | GUIDES
            or (path.startswith("mani_skill/") and not path.startswith("mani_skill/assets/")
                and suffix in {".py", ".json", ".xml", ".yaml", ".toml"})
            or (path.startswith("tests/") and suffix == ".py"))


def fill_cache(api, cache, entries):
    """只取固定树中现有缓存缺少的对象。"""
    git = api["git"]
    if not (cache / ".git").is_dir():
        cache.mkdir(parents=True, exist_ok=True)
        git(cache, "init", "--template=")
        git(cache, "remote", "add", "origin", REMOTE)
        git(cache, "config", "remote.origin.promisor", "true")
        git(cache, "config", "remote.origin.partialclonefilter", "blob:none")
    known = set(git(cache, "cat-file", "--batch-all-objects", "--batch-check=%(objectname)").splitlines())
    missing = list(dict.fromkeys(blob.sha for blob in entries if blob.sha not in known))
    for start in range(0, len(missing), 25):
        api["fetch_blobs"](cache, missing[start:start + 25])
        print(f"Git 对象 {min(start + 25, len(missing))}/{len(missing)}", flush=True)


def extract_blob(blob, process, cache):
    """读取并核对一份 Git blob，再以原始字节写到运行副本。"""
    process.stdin.write(blob.sha.encode() + b"\n")
    process.stdin.flush()
    digest, kind, size = process.stdout.readline().split()
    assert digest.decode() == blob.sha and kind == b"blob"
    data = process.stdout.read(int(size))
    assert process.stdout.read(1) == b"\n"
    assert hashlib.sha1(b"blob " + size + b"\0" + data).hexdigest() == blob.sha
    file = cache / blob.path
    file.parent.mkdir(parents=True, exist_ok=True)
    file.write_bytes(data)
    return {"path": blob.path, "blob": blob.sha, "size": len(data)}


def export_files(cache, entries):
    """通过 Git 批量接口导出并验证整组文件。"""
    with subprocess.Popen(["git", "-C", str(cache), "cat-file", "--batch"],
                          stdin=subprocess.PIPE, stdout=subprocess.PIPE) as process:
        files = [extract_blob(blob, process, cache) for blob in entries]
        process.stdin.close()
        if process.wait(timeout=15):
            raise RuntimeError("Git 批量导出未成功完成")
    return files


def pin_runtime_head(api, repo, cache):
    """复制精确提交对象，供上游记录器读取实际运行版本。"""
    commit = subprocess.check_output(["git", "-C", str(repo), "cat-file", "commit", REVISION])
    result = subprocess.check_output(["git", "-C", str(cache), "hash-object", "-t", "commit", "-w", "--stdin"],
                                     input=commit, text=False).decode().strip()
    assert result == REVISION
    api["git"](cache, "update-ref", "--no-deref", "HEAD", REVISION)
    assert api["git"](cache, "rev-parse", "HEAD") == REVISION


def main():
    """为固定源码创建可审计运行副本，保留登记仓库。"""
    root = Path(os.environ["EW_ROOT"])
    repo = Path(os.environ["EW_REPO"])
    cache = root / "cache/P107/audited-source"
    api = runpy.run_path(root / "scripts/source_checkout.py")
    if api["git"](repo, "rev-parse", "HEAD") != REVISION:
        raise SystemExit("固定源码提交不匹配")
    entries = [blob for blob in api["regular_blobs"](repo, REVISION) if uses_source(blob.path)]
    fill_cache(api, cache, entries)
    manifest = export_files(cache, entries)
    pin_runtime_head(api, repo, cache)
    output = {"commit": REVISION, "files": manifest, "file_count": len(manifest)}
    (Path(os.environ["EW_RUN_DIR"]) / "source-blobs.json").write_text(
        json.dumps(output, indent=2) + "\n", encoding="utf-8"
    )
    print(f"已校验并导出 {len(manifest)} 个文件，提交 {REVISION}")


if __name__ == "__main__":
    main()
