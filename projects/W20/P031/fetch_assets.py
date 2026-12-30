"""从固定 Git 修订获取官方 DROID 样例，并验证 Git LFS 中的摘要。"""

import hashlib
import os
import shutil
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path


REVISION = "83485ee431d67abd90f3d7032e917df368bef05f"
ROOT = Path(os.environ["EW_ROOT"])
SOURCE = ROOT / "upstream/W20/P031/demo_data/droid_sample"
ASSETS = ROOT / "assets/P031/droid_sample"
BASE = f"https://media.githubusercontent.com/media/NVIDIA/Isaac-GR00T/{REVISION}/demo_data/droid_sample"


def checksum(path):
    """取得本地普通文件的 SHA-256。"""
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def fetch(path):
    """复制普通元数据，或根据 LFS 指针获取和验证二进制样例。"""
    relative = path.relative_to(SOURCE)
    destination = ASSETS / relative
    destination.parent.mkdir(parents=True, exist_ok=True)
    if relative.parts[0] == "meta":
        shutil.copyfile(path, destination)
        return f"{checksum(destination)}  {relative}"
    header, digest, count = path.read_text().splitlines()
    assert header == "version https://git-lfs.github.com/spec/v1"
    expected = digest.removeprefix("oid sha256:")
    length = int(count.removeprefix("size "))
    if not destination.is_file() or checksum(destination) != expected:
        pending = destination.with_suffix(".pending")
        with urllib.request.urlopen(f"{BASE}/{relative.as_posix()}", timeout=25) as response, pending.open("wb") as output:
            shutil.copyfileobj(response, output)
        if pending.stat().st_size != length or checksum(pending) != expected:
            raise ValueError(f"invalid LFS sample {relative}")
        pending.replace(destination)
    return f"{expected}  {relative}"


if __name__ == "__main__":
    files = sorted(path for path in SOURCE.rglob("*") if path.is_file())
    with ThreadPoolExecutor(max_workers=4) as workers:
        manifest = list(workers.map(fetch, files))
    run = Path(os.environ["EW_RUN_DIR"])
    (run / "inputs.sha256").write_text("\n".join(manifest) + "\n")
    print(f"verified official DROID sample: {len(manifest)} files")
