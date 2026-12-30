"""按固定 HTTP 对象分片下载 TUM 官方公开档案。"""

import argparse
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
import hashlib
from http.client import HTTPException
import os
from pathlib import Path, PurePosixPath
import tarfile
import time
from urllib.request import Request, urlopen


SLICE = 32 * 1024**2


@dataclass(frozen=True)
class Dataset:
    """供课程复跑校验的固定服务器对象。"""

    name: str
    url: str
    suffix: str
    size: int
    etag: str
    required: tuple[str, ...]


DATASETS = {
    "rgbd": Dataset(
        "rgbd_dataset_freiburg1_xyz",
        "https://cvg.cit.tum.de/rgbd/dataset/freiburg1/rgbd_dataset_freiburg1_xyz.tgz",
        ".tgz", 448204271, '"1ab70def-4ae2a1dc2ae80"',
        ("rgb.txt", "depth.txt", "groundtruth.txt"),
    ),
    "vio": Dataset(
        "dataset-room1_512_16",
        "https://cdn2.vision.in.tum.de/tumvi/exported/euroc/512_16/dataset-room1_512_16.tar",
        ".tar", 1707110400, '"65c07000-56a1330f0e330"',
        ("mav0/cam0/data.csv", "mav0/cam1/data.csv", "mav0/imu0/data.csv"),
    ),
}


def continue_range(dataset, temp, first, last):
    """校验官方镜像的字节范围，从已有前缀继续读取。"""
    offset = temp.stat().st_size if temp.is_file() else 0
    if offset == last - first + 1:
        return
    start = first + offset
    request = Request(dataset.url, headers={"Range": f"bytes={start}-{last}", "If-Range": dataset.etag})
    with urlopen(request, timeout=35) as response:
        if (response.status != 206 or response.headers.get("ETag") != dataset.etag
                or response.headers.get("Content-Range") != f"bytes {start}-{last}/{dataset.size}"):
            raise ValueError(f"HTTP {response.status} response does not match archive at {start}")
        with temp.open("ab") as out:
            while block := response.read(1024**2):
                out.write(block)


def fetch_chunk(dataset, directory, first, last):
    """核对同一 ETag、部分响应和分片长度。"""
    length = last - first + 1
    path = directory / f"{first:010d}.bin"
    if path.is_file() and path.stat().st_size == length:
        return path
    temp = path.with_suffix(".part")
    for attempt in range(3):
        try:
            continue_range(dataset, temp, first, last)
            if temp.stat().st_size != length:
                raise ValueError(f"incomplete chunk at {first}")
            temp.replace(path)
            print(f"verified bytes {first}-{last}", flush=True)
            return path
        except (OSError, HTTPException, ValueError) as error:
            if attempt == 2:
                raise
            print(f"retry byte {first} after {type(error).__name__}", flush=True)
            time.sleep(2**attempt)


def inspect_archive(path, dataset):
    """接受单一官方样例目录和普通文件，保留成员列表。"""
    listing = []
    with tarfile.open(path, "r:*") as bundle:
        for member in bundle:
            name = PurePosixPath(member.name)
            if (not name.parts or name.parts[0] != dataset.name or ".." in name.parts
                    or not (member.isdir() or member.isfile())):
                raise ValueError(f"unexpected archive member {member.name}")
            listing.append(member.name)
    assert {f"{dataset.name}/{file}" for file in dataset.required} <= set(listing)
    return "\n".join(listing) + "\n"


def main():
    """验证归档、计算 SHA-256 并保存下载证据。"""
    parser = argparse.ArgumentParser()
    parser.add_argument("variant", choices=DATASETS, nargs="?", default="rgbd")
    args = parser.parse_args()
    dataset = DATASETS[args.variant]
    root = Path(os.environ["EW_ROOT"])
    run = Path(os.environ["EW_RUN_DIR"])
    cache = root / "cache/P045" / dataset.name
    target = root / "assets/P045" / f"{dataset.name}{dataset.suffix}"
    cache.mkdir(parents=True, exist_ok=True)
    target.parent.mkdir(parents=True, exist_ok=True)
    if not target.is_file():
        blocks = [(dataset, cache, first, min(dataset.size, first + SLICE) - 1)
                  for first in range(0, dataset.size, SLICE)]
        with ThreadPoolExecutor(max_workers=6) as pool:
            chunks = list(pool.map(lambda item: fetch_chunk(*item), blocks))
        temp = cache / ("assembled" + dataset.suffix)
        with temp.open("wb") as out:
            for chunk in chunks:
                with chunk.open("rb") as source:
                    while piece := source.read(1024**2):
                        out.write(piece)
        assert temp.stat().st_size == dataset.size
        (run / "archive.txt").write_text(inspect_archive(temp, dataset))
        temp.replace(target)
    with target.open("rb") as source:
        digest = hashlib.file_digest(source, "sha256").hexdigest()
    result = f"{digest}  {target}\n"
    (run / "assets.sha256").write_text(result)
    print(result, end="")


if __name__ == "__main__":
    main()
