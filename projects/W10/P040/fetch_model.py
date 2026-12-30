"""下载公开模型的字节分片并核对官方 SHA-256。"""

import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
from http.client import HTTPException
import os
from pathlib import Path
import shutil
import time
from urllib.error import URLError
from urllib.request import Request, urlopen


CHUNK_SIZE = 64 * 1024**2


def continue_slice(url, partial, first, last, size):
    """从已有的范围前缀继续，先验证本次响应头。"""
    offset = partial.stat().st_size if partial.is_file() else 0
    expected = last - first + 1
    if offset == expected:
        return
    if offset > expected:
        raise ValueError("the staged range exceeds its declared size")
    start = first + offset
    request = Request(url, headers={"Range": f"bytes={start}-{last}"})
    with urlopen(request, timeout=25) as response:
        if response.status != 206 or response.headers.get("Content-Range") != f"bytes {start}-{last}/{size}":
            raise ValueError(f"range rejected HTTP {response.status} for {start}-{last}")
        with partial.open("ab") as output:
            while block := response.read(1024**2):
                output.write(block)


def download_slice(url, path, first, last, size):
    """验证分片大小，保留前缀并有界重试。"""
    expected = last - first + 1
    if path.is_file() and path.stat().st_size == expected:
        return path
    partial = path.with_suffix(".part")
    attempts = 5
    for attempt in range(attempts):
        try:
            continue_slice(url, partial, first, last, size)
            if partial.stat().st_size != expected:
                raise ValueError("downloaded slice has an unexpected length")
            partial.replace(path)
            print(f"verified bytes {first}-{last}", flush=True)
            return path
        except (OSError, URLError, HTTPException, ValueError) as error:
            if attempt == attempts - 1:
                raise RuntimeError(f"{first}-{last}: {type(error).__name__}: {error}") from None
            time.sleep(2**attempt)


def check_file(path, size, expected):
    """核对大小和发行方记录的完整对象摘要。"""
    assert path.stat().st_size == size
    with path.open("rb") as source:
        digest = hashlib.file_digest(source, "sha256").hexdigest()
    if digest != expected:
        raise ValueError(f"unexpected model digest {digest}")
    return f"{digest}  {path}\n"


def combine_files(parts, target):
    """按逻辑顺序拼接分片。"""
    with target.open("wb") as out:
        for part in parts:
            with part.open("rb") as source:
                shutil.copyfileobj(source, out, 4 * 1024**2)


def divide_block(job, piece_size):
    """用更小的区间续取已落盘的前缀之后的内容。"""
    url, path, first, last, size = job
    expected = last - first + 1
    if path.is_file() and path.stat().st_size == expected:
        return path, [], expected
    prefix = path.with_suffix(".part")
    offset = prefix.stat().st_size if prefix.is_file() else 0
    assert offset <= expected
    split_dir = path.parent / f"pieces-{piece_size}"
    split_dir.mkdir(exist_ok=True)
    requests = [(url, split_dir / f"{start:012d}.bin", start, min(start + piece_size, last + 1) - 1, size)
                for start in range(first + offset, last + 1, piece_size)]
    return prefix, requests, expected


def fetch_in_pieces(pool, jobs, piece_size):
    """复用原有完整块和前缀，拼接经范围核验的子块。"""
    blocks = [(job[1], *divide_block(job, piece_size)) for job in jobs]
    queue = [part for _, _, ranges, _ in blocks for part in ranges]
    fetched = iter(pool.map(lambda item: download_slice(*item), queue))
    for path, prefix, ranges, expected in blocks:
        if path.is_file():
            assert path.stat().st_size == expected
            continue
        tail = [next(fetched) for _ in ranges]
        parts = ([prefix] if prefix.is_file() else []) + tail
        assembling = path.with_suffix(".assembled")
        combine_files(parts, assembling)
        assert assembling.stat().st_size == expected
        assembling.replace(path)
    return [job[1] for job in jobs]


def download_model(url, target, size, digest, workers, piece_size=None):
    """集中保留可继续的分片，验证完毕才放到可运行资产目录。"""
    if target.is_file():
        return check_file(target, size, digest)
    cache = Path(os.environ["EW_ROOT"], "cache", target.parent.name, "models", digest)
    cache.mkdir(parents=True, exist_ok=True)
    jobs = [(url, cache / f"{first:012d}.bin", first, min(first + CHUNK_SIZE, size) - 1, size)
            for first in range(0, size, CHUNK_SIZE)]
    with ThreadPoolExecutor(max_workers=workers) as pool:
        if piece_size:
            parts = fetch_in_pieces(pool, jobs, piece_size)
        else:
            parts = list(pool.map(lambda job: download_slice(*job), jobs))
    assembling = cache / "assembled"
    combine_files(parts, assembling)
    check_file(assembling, size, digest)
    target.parent.mkdir(parents=True, exist_ok=True)
    assembling.replace(target)
    return f"{digest}  {target}\n"


def main():
    """按实际平台下载并留证。"""
    args = argparse.ArgumentParser()
    args.add_argument("url")
    args.add_argument("target", type=Path)
    args.add_argument("size", type=int)
    args.add_argument("sha256")
    args.add_argument("--workers", type=int, default=4)
    args.add_argument("--subchunk-mib", type=int)
    parsed = args.parse_args()
    piece_size = parsed.subchunk_mib * 1024**2 if parsed.subchunk_mib else None
    result = download_model(parsed.url, parsed.target, parsed.size, parsed.sha256, parsed.workers, piece_size)
    Path(os.environ["EW_RUN_DIR"], "assets.sha256").write_text(result)
    print(result, end="")


if __name__ == "__main__":
    main()
