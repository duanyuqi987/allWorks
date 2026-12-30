"""在公开 Apple CDN 上按可验证的字节范围续取 Depth Pro 权重。"""

from concurrent.futures import ThreadPoolExecutor
import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import sys

URL = "https://ml-site.cdn-apple.com/models/depth-pro/depth_pro.pt"
SIZE = 1_904_446_787
CHUNK_SIZE = 32 * 1024 * 1024


def download_range(job):
    """验证 206、Content-Range 和实际长度后返回片段路径。"""
    run, first, last = job
    data = run / f"{first:012d}-{last:012d}.part"
    headers = data.with_suffix(".headers")
    command = ["curl", "--fail", "--silent", "--show-error", "--location", "--retry", "2",
               "--retry-all-errors", "--max-time", "100", "--range", f"{first}-{last}",
               "--dump-header", str(headers), "--output", str(data), "--write-out", "%{http_code}",
               URL]
    result = subprocess.check_output(command, text=True).strip()
    expected = f"content-range: bytes {first}-{last}/{SIZE}"
    if result != "206" or expected not in headers.read_text().lower() or data.stat().st_size != last - first + 1:
        raise ValueError(f"unexpected response for bytes {first}-{last}")
    print(f"bytes {first}-{last} complete", flush=True)
    return data


def assemble(prefix, run, target):
    """共用已有连续前缀，校验全部分段后按顺序落盘。"""
    offset = prefix.stat().st_size
    if offset <= 0 or offset >= SIZE:
        raise ValueError(f"invalid proven prefix length: {offset}")
    jobs = [(run, first, min(first + CHUNK_SIZE, SIZE) - 1)
            for first in range(offset, SIZE, CHUNK_SIZE)]
    with ThreadPoolExecutor(max_workers=3) as pool:
        segments = list(pool.map(download_range, jobs))
    partial = run / "assembled.pt"
    with partial.open("wb") as output:
        for path in [prefix, *segments]:
            with path.open("rb") as stream:
                shutil.copyfileobj(stream, output, length=1 << 20)
    if partial.stat().st_size != SIZE:
        raise ValueError("assembled file length differs from the official object")
    os.link(partial, target)
    partial.unlink()


def main(prefix):
    """保存完整文件和 SHA-256，保留分段日志以便排查。"""
    run = Path(os.environ["EW_RUN_DIR"])
    target = Path(os.environ["EW_ROOT"]) / "assets/P038/depth_pro.pt"
    if not target.exists():
        assemble(prefix, run, target)
    if target.stat().st_size != SIZE:
        raise ValueError("unexpected checkpoint size")
    digest = hashlib.sha256()
    with target.open("rb") as stream:
        for block in iter(lambda: stream.read(1 << 20), b""):
            digest.update(block)
    result = f"{digest.hexdigest()}  {target}\n"
    (run / "assets.sha256").write_text(result)
    print(result, end="")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
