"""仅下载 ESP-IDF v5.5.1 P4 编译所需的已固定发行工具。"""

import hashlib
import json
import os
import shutil
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from http.client import HTTPException
from pathlib import Path


ROOT = Path(os.environ["EW_ROOT"])
SDK = ROOT / "cache/P006/esp-idf-v5.5.1"
STORE = ROOT / "envs/P006/idf-tools/dist"
BLOCK = 8 * 1024 * 1024
MIRROR = "https://dl.espressif.com/github_assets/"
TOOLS = {"riscv32-esp-elf", "esp-rom-elfs", "ninja"}


def fetch_piece(job):
    """续传固定字节区间，校验 HTTP Range 后写入文件。"""
    url, offset, total, path = job
    end = min(offset + BLOCK, total) - 1
    length = end - offset + 1
    if path.is_file() and path.stat().st_size == length:
        return
    for index in range(4):
        root = url.replace("https://github.com/", MIRROR) if index < 3 else url
        request = urllib.request.Request(f"{root}?part={offset}&retry={index}", headers={
            "Range": f"bytes={offset}-{end}", "Accept-Encoding": "identity",
        })
        try:
            with urllib.request.urlopen(request, timeout=34) as response:
                if response.status != 206 or response.headers.get("Content-Range") != f"bytes {offset}-{end}/{total}":
                    raise OSError(f"unexpected range from {root}")
                data = response.read()
            if len(data) != length:
                raise OSError(f"incomplete range {offset}-{end}")
            path.write_bytes(data)
            return
        except (OSError, HTTPException):
            if index == 3:
                raise


def digest(file):
    """计算备选工具档案的 SHA-256。"""
    with file.open("rb") as source:
        return hashlib.file_digest(source, "sha256").hexdigest()


def fetch_tool(record, workers):
    """从官方镜像读取工具档案并校验发布摘要。"""
    url = record["url"]
    target = STORE / record.get("rename_dist", url.rsplit("/", maxsplit=1)[-1])
    if target.is_file() and digest(target) == record["sha256"]:
        return target
    parts = STORE / "parts" / target.name
    parts.mkdir(parents=True, exist_ok=True)
    offsets = list(range(0, record["size"], BLOCK))
    list(workers.map(fetch_piece, ((url, start, record["size"], parts / str(start)) for start in offsets)))
    pending = target.with_suffix(".pending")
    with pending.open("wb") as output:
        for start in offsets:
            with (parts / str(start)).open("rb") as chunk:
                shutil.copyfileobj(chunk, output)
    if digest(pending) != record["sha256"]:
        raise ValueError(f"official digest mismatch: {target.name}")
    pending.replace(target)
    return target


if __name__ == "__main__":
    metadata = json.loads((SDK / "tools/tools.json").read_text())
    manifest = []
    STORE.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(max_workers=12) as workers:
        for tool in metadata["tools"]:
            if tool["name"] not in TOOLS:
                continue
            version = next(candidate for candidate in tool["versions"] if candidate["status"] == "recommended")
            record = version.get("linux-amd64") or version["any"]
            target = fetch_tool(record, workers)
            manifest.append(f"{record['sha256']}  {target}")
            print(f"verified {tool['name']} {version['name']}", flush=True)
    assert len(manifest) == len(TOOLS)
    (Path(os.environ["EW_RUN_DIR"]) / "idf-toolchain.sha256").write_text("\n".join(manifest) + "\n")
