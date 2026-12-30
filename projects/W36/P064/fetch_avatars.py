"""读取发行版的头像 SVG，逐项用 Git LFS 摘要验证。"""

import hashlib
import os
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path


REV = "2679150eefca398121e6d8685977dd139aee73b0"
ROOT = Path(os.environ["EW_ROOT"])
SOURCE = ROOT / "upstream/W36/P064"
COPY = ROOT / "envs/P064" / REV / "source"
BASE = f"https://media.githubusercontent.com/media/pollen-robotics/reachy_mini_conversation_app/{REV}"


def fetch(pointer):
    """将上游 LFS 指针替换为已校验的原件，写入私有源码副本。"""
    relative = pointer.relative_to(SOURCE)
    destination = COPY / relative
    _, digest, size = pointer.read_text().splitlines()
    expected = digest.removeprefix("oid sha256:")
    with urllib.request.urlopen(f"{BASE}/{relative.as_posix()}", timeout=25) as response:
        content = response.read()
    if len(content) != int(size.removeprefix("size ")) or hashlib.sha256(content).hexdigest() != expected:
        raise ValueError(f"avatar checksum mismatch: {relative}")
    assert b"<svg" in content
    pending = destination.with_suffix(".pending")
    pending.write_bytes(content)
    pending.replace(destination)
    return f"{expected}  {relative}"


if __name__ == "__main__":
    files = sorted(SOURCE.glob("src/reachy_mini_conversation_app/static/avatars/*.svg"))
    pointers = [path for path in files if path.read_bytes().startswith(b"version https://git-lfs.github.com/spec/v1")]
    with ThreadPoolExecutor(max_workers=4) as workers:
        manifest = list(workers.map(fetch, pointers))
    evidence = Path(os.environ["EW_RUN_DIR"]) / "avatars.sha256"
    evidence.write_text("\n".join(manifest) + "\n")
    print(f"verified SVG avatars: {len(manifest)}")
