"""从 PyPI 可恢复地获取 P024 的大型轮包并核对发行摘要。"""

import hashlib
import json
import os
import shutil
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path


BLOCK = 4 * 1024 * 1024
PACKAGES = {
    "jaxlib": ("0.10.1", "jaxlib-0.10.1-cp312-cp312-manylinux_2_27_x86_64.whl"),
    "pyarrow": ("27.0.0", "pyarrow-27.0.0-cp312-cp312-manylinux_2_28_x86_64.whl"),
    "warp-lang": ("1.20.0", "warp_lang-1.20.0-py3-none-manylinux_2_28_x86_64.whl"),
}
CACHE = Path(os.environ["EW_ROOT"]) / "cache/P024/wheels"
RUN = Path(os.environ["EW_RUN_DIR"])


def download_block(meta, offset, part):
    """校验所选区间长度后写入可复用的分块路径。"""
    end = min(offset + BLOCK, meta["size"]) - 1
    expected = end - offset + 1
    if part.is_file() and part.stat().st_size == expected:
        return
    for attempt in range(4):
        try:
            req = urllib.request.Request(
                f"{meta['url']}?allworks_part={offset}&retry={attempt}",
                headers={"Range": f"bytes={offset}-{end}", "Accept-Encoding": "identity"},
            )
            with urllib.request.urlopen(req, timeout=45) as response:
                if response.status != 206 or response.headers["Content-Range"] != f"bytes {offset}-{end}/{meta['size']}":
                    raise OSError(f"unexpected range response for chunk {offset}")
                content = response.read(expected + 1)
            if len(content) != expected:
                raise OSError(f"short chunk {offset}: expected {expected}, received {len(content)}")
            part.write_bytes(content)
            return
        except (urllib.error.URLError, TimeoutError, OSError):
            if attempt == 3:
                raise
            time.sleep(2**attempt)


def metadata(package, version, filename):
    """读取 PyPI 固定发行版本的文件信息和 SHA-256。"""
    with urllib.request.urlopen(f"https://pypi.org/pypi/{package}/{version}/json", timeout=30) as page:
        release = json.load(page)
    return next(obj for obj in release["urls"] if obj["filename"] == filename)


def assemble(destination, pieces, expected_sha):
    """按字节顺序恢复轮包，摘要正确后才发布。"""
    temporary = destination.with_suffix(".pending")
    with temporary.open("wb") as stream:
        for part in pieces:
            with part.open("rb") as data:
                shutil.copyfileobj(data, stream, length=BLOCK)
    with temporary.open("rb") as stream:
        actual = hashlib.file_digest(stream, "sha256").hexdigest()
    if actual != expected_sha:
        raise ValueError(f"invalid release digest: {destination.name}")
    temporary.replace(destination)


def main():
    """保存旧系统解析所需的轮包与下载来源。"""
    CACHE.mkdir(parents=True, exist_ok=True)
    records = {}
    jobs = []
    for package, (version, name) in PACKAGES.items():
        info = metadata(package, version, name)
        expected = info["digests"]["sha256"]
        pieces = [CACHE / (name + f".{i}.part") for i in range(0, info["size"], BLOCK)]
        records[name] = {"sha256": expected, "size": info["size"], "url": info["url"]}
        path = CACHE / name
        if path.is_file():
            with path.open("rb") as stream:
                if hashlib.file_digest(stream, "sha256").hexdigest() == expected:
                    continue
        jobs.append((info, pieces))
    with ThreadPoolExecutor(max_workers=8) as pool:
        for info, pieces in jobs:
            for result in pool.map(
                download_block, [info] * len(pieces), range(0, info["size"], BLOCK), pieces
            ):
                assert result is None
            name = info["filename"]
            assemble(CACHE / name, pieces, info["digests"]["sha256"])
            print(f"verified {name}", flush=True)
    (RUN / "wheels.json").write_text(json.dumps(records, indent=2) + "\n")


if __name__ == "__main__":
    main()
