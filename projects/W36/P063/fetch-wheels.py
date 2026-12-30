"""分段获取已解析的主要 Python 3.12 轮包并校验 PyPI 摘要。"""

import hashlib
from http.client import HTTPException
import json
import os
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from packaging.tags import sys_tags
from packaging.utils import parse_wheel_filename


VERSIONS = {
    "av": "19.1.0", "babel": "2.19.0", "blis": "1.3.4", "ctranslate2": "4.9.5",
    "curated-tokenizers": "0.0.10", "espeakng-loader": "0.2.4", "numpy": "2.6.0",
    "onnxruntime": "1.32.0", "pillow": "13.0.0", "scipy": "1.18.1", "spacy": "3.8.21",
    "transformers": "5.20.2", "lingua-language-detector": "2.2.0",
}
BLOCK = 2 * 1024 * 1024
CACHE = Path(os.environ["EW_ROOT"]) / "cache/P063/wheels"
TAGS = {tag: index for index, tag in enumerate(sys_tags())}


def metadata(spec):
    """选择当前 CPython 和 glibc 接受的最佳官方 wheel。"""
    name, version = spec
    with urllib.request.urlopen(f"https://pypi.org/pypi/{name}/{version}/json", timeout=16) as response:
        release = json.load(response)
    compatible = []
    for file in release["urls"]:
        if not file["filename"].endswith(".whl"):
            continue
        tags = parse_wheel_filename(file["filename"])[-1]
        order = [TAGS[tag] for tag in tags if tag in TAGS]
        if order:
            compatible.append((min(order), file))
    return min(compatible, key=lambda item: item[0])[1]


def download(job):
    """下载单一区间，校验长度和 Content-Range 后保存。"""
    file, start = job
    end = min(start + BLOCK, file["size"]) - 1
    part_dir = CACHE / "parts" / file["filename"]
    part_dir.mkdir(parents=True, exist_ok=True)
    part = part_dir / str(start)
    if part.is_file() and part.stat().st_size == end - start + 1:
        return
    for attempt in range(4):
        req = urllib.request.Request(file["url"] + f"?allworks={start}&attempt={attempt}",
                                     headers={"Range": f"bytes={start}-{end}", "Accept-Encoding": "identity"})
        try:
            with urllib.request.urlopen(req, timeout=28) as response:
                if response.status != 206 or response.headers["Content-Range"] != f"bytes {start}-{end}/{file['size']}":
                    raise OSError(f"unexpected range response for {file['filename']}")
                content = response.read()
            if len(content) != end - start + 1:
                raise OSError(f"short range for {part}")
            part.write_bytes(content)
            return
        except (OSError, HTTPException):
            if attempt == 3:
                raise


def sha(path):
    """以流方式得到本地文件的 SHA-256。"""
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def assemble(file):
    """合并完成的区间，通过发行摘要后发布。"""
    name = file["filename"]
    pending = (CACHE / name).with_suffix(".pending")
    with pending.open("wb") as output:
        for start in range(0, file["size"], BLOCK):
            output.write((CACHE / "parts" / name / str(start)).read_bytes())
    if sha(pending) != file["digests"]["sha256"]:
        raise ValueError(f"release digest mismatch for {name}")
    pending.replace(CACHE / name)
    print(f"verified {name}", flush=True)


if __name__ == "__main__":
    CACHE.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(max_workers=14) as pool:
        releases = list(pool.map(metadata, VERSIONS.items()))
        pending = [file for file in releases if not (CACHE / file["filename"]).is_file()
                   or sha(CACHE / file["filename"]) != file["digests"]["sha256"]]
        list(pool.map(download, ((file, start) for file in pending for start in range(0, file["size"], BLOCK))))
    for file in pending:
        assemble(file)
    info = {file["filename"]: {"sha256": file["digests"]["sha256"], "size": file["size"], "url": file["url"]}
            for file in releases}
    Path(os.environ["EW_RUN_DIR"], "wheels.json").write_text(json.dumps(info, indent=2) + "\n")
