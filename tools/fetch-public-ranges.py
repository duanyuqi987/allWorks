#!/usr/bin/python3
"""按公开发行元数据分段获取资产，核对原始摘要并记录 SHA-256。"""

import argparse
from concurrent.futures import ThreadPoolExecutor
from functools import partial
import hashlib
import os
from pathlib import Path
import re
import shutil
import subprocess
from urllib.parse import urlsplit


CHUNK = 16 * 1024 * 1024


def download_chunk(first, size, url, cache):
    """校验响应中的实际字节范围，再原子记录可复用分段。"""
    last = min(first + CHUNK, size) - 1
    path = cache / f"{first:012d}-{last:012d}.bytes"
    if path.is_file() and path.stat().st_size == last - first + 1:
        return path
    prefix = path.with_suffix(".verified")
    for _attempt in range(8):
        offset = prefix.stat().st_size if prefix.is_file() else 0
        if offset == last - first + 1:
            break
        append_range(prefix, first + offset, last, size, url)
    if not prefix.is_file() or prefix.stat().st_size != last - first + 1:
        raise ValueError(f"incomplete range {first}-{last}")
    prefix.replace(path)
    print(f"bytes {first}-{last} verified", flush=True)
    return path


def append_range(prefix, start, last, size, url):
    """只追加 Content-Range 正确且实际收到的前缀，允许下一次继续。"""
    temporary = prefix.with_suffix(".response")
    response = subprocess.run(
        ["curl", "-fLsS", "--max-time", "75", "--range", f"{start}-{last}",
         "--dump-header", "-", "--output", str(temporary), url], capture_output=True,
    )
    ranges = re.findall(rb"(?im)^content-range: ([^\r\n]+)", response.stdout)
    expected = f"bytes {start}-{last}/{size}".encode()
    if ranges and ranges[-1] == expected and temporary.is_file():
        received = temporary.stat().st_size
        if 0 < received <= last - start + 1:
            with prefix.open("ab") as stream, temporary.open("rb") as source:
                shutil.copyfileobj(source, stream, length=2**20)
    temporary.unlink(missing_ok=True)


def file_digest(file, algorithm):
    """读取本地文件并返回校验值。"""
    digest = hashlib.new(algorithm)
    with file.open("rb") as stream:
        for block in iter(lambda: stream.read(2**20), b""):
            digest.update(block)
    return digest.hexdigest()


def assemble(path, parts, size, algorithm, expected):
    """拼接全部片段，验证后的文件才进入 assets。"""
    pending = path.with_suffix(path.suffix + ".incoming")
    with pending.open("wb") as stream:
        for item in parts:
            with item.open("rb") as source:
                shutil.copyfileobj(source, stream, length=2**20)
    if pending.stat().st_size != size or file_digest(pending, algorithm) != expected:
        raise ValueError(f"asset did not match release integrity: {path}")
    pending.replace(path)


def main():
    """以当前项目及发行摘要为键复用下载分段。"""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url")
    parser.add_argument("filename")
    parser.add_argument("size", type=int)
    parser.add_argument("checksum")
    parser.add_argument("--algorithm", choices=("sha256", "sha1"), default="sha256")
    parser.add_argument("--workers", type=int, choices=range(1, 17), default=6, metavar="1–16")
    args = parser.parse_args()
    digest_pattern = {"sha256": r"[a-f0-9]{64}", "sha1": r"[a-f0-9]{40}"}[args.algorithm]
    if (urlsplit(args.url).scheme != "https" or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._+-]*", args.filename)
            or args.size <= 0 or not re.fullmatch(digest_pattern, args.checksum)):
        parser.error("HTTPS release URL, size, and published checksum required")
    root, project = Path(os.environ["EW_ROOT"]), os.environ["EW_PROJECT"]
    destination = root / "assets" / project / args.filename
    destination.parent.mkdir(parents=True, exist_ok=True)
    if not destination.exists():
        cache = root / "cache" / project / "ranges" / args.checksum
        cache.mkdir(parents=True, exist_ok=True)
        fetch = partial(download_chunk, size=args.size, url=args.url, cache=cache)
        with ThreadPoolExecutor(max_workers=args.workers) as pool:
            parts = list(pool.map(fetch, range(0, args.size, CHUNK)))
        assemble(destination, parts, args.size, args.algorithm, args.checksum)
    if destination.stat().st_size != args.size or file_digest(destination, args.algorithm) != args.checksum:
        raise SystemExit(f"unexpected file at {destination}")
    run = Path(os.environ["EW_RUN_DIR"])
    if args.algorithm == "sha1":
        (run / "assets.sha1").write_text(f"{args.checksum}  {destination}\n")
    result = f"{file_digest(destination, 'sha256')}  {destination}"
    (run / "assets.sha256").write_text(result + "\n")
    print(result)


if __name__ == "__main__":
    main()
