"""下载官方 FoundationPose 权重或 NVIDIA CUDA 12.8.1 编译组件。"""

import fcntl
import hashlib
import json
import os
import sys
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from http.client import HTTPException
from pathlib import Path


DRIVE = "https://drive.usercontent.google.com/download?id={}&export=download&confirm=t"
CUDA = "https://developer.download.nvidia.com/compute/cuda/redist/"
WINDOW_BYTES = 8 * 1024 * 1024
WEIGHTS = {
    "2023-10-28-18-33-37/config.yml": ("1477-st1s1TxXN6oqfM5ZnsQwd8BCzVg1", 708),
    "2023-10-28-18-33-37/model_best.pth": ("1E9FPB5WFIBMLrOJqZLpoVOK4Mjzrrxhv", 68220109),
    "2024-01-11-20-02-45/config.yml": ("1kQkQG-q_VvLRozv30hyeLB7P_jiEEqiE", 778),
    "2024-01-11-20-02-45/model_best.pth": ("1Zdjnkn4EHOI5_k08apofwRgTjWpai4E4", 190229389),
}


def download_piece(url, total, start, stop, output):
    """保留部分数据，续传时校验服务器返回的精确字节区间。"""
    length = stop - start + 1
    for attempt in range(12):
        offset = output.stat().st_size if output.is_file() else 0
        if offset == length:
            return
        expected = f"bytes {start + offset}-{stop}/{total}"
        delimiter = "&" if "?" in url else "?"
        address = f"{url}{delimiter}ew_range={start + offset}&retry={attempt}"
        request = urllib.request.Request(address, headers={"Range": f"bytes={start + offset}-{stop}",
                                         "Accept-Encoding": "identity", "User-Agent": "Mozilla/5.0"})
        try:
            with urllib.request.urlopen(request, timeout=25) as response, output.open("ab") as stream:
                if response.status != 206 or response.headers.get("Content-Range") != expected:
                    raise OSError(f"区间不符：{expected}")
                for block in iter(lambda: response.read(128 * 1024), b""):
                    stream.write(block)
        except (OSError, HTTPException):
            if attempt == 11:
                raise
    if output.stat().st_size != length:
        raise OSError(f"区间传输未完成：{start}-{stop}")


def assemble(parts, destination, expected_size, expected_hash):
    """拼接来源字节并校验文件长度及已发布的摘要。"""
    pending = destination.with_suffix(destination.suffix + ".pending")
    digest = hashlib.sha256()
    with pending.open("wb") as output:
        for part in parts:
            data = part.read_bytes()
            digest.update(data)
            output.write(data)
    actual = digest.hexdigest()
    if pending.stat().st_size != expected_size or (expected_hash and expected_hash != actual):
        raise ValueError(f"发行文件未通过完整性校验：{destination.name}")
    pending.replace(destination)
    return actual


def select_payloads(root, kind):
    """只选择官方模型推理所需权重或版本匹配的 CUDA 开发组件。"""
    if kind == "weights":
        return [(DRIVE.format(key), root / "assets/P042/weights" / name, size, None)
                for name, (key, size) in WEIGHTS.items()]
    if kind != "cuda":
        raise ValueError("下载范围应为 weights 或 cuda")
    manifest = CUDA + "redistrib_12.8.1.json"
    with urllib.request.urlopen(manifest, timeout=25) as source:
        release = json.load(source)
    payloads = []
    for name in ("cuda_nvcc", "cuda_cudart", "cuda_cccl"):
        artifact = release[name]["linux-x86_64"]
        path = artifact["relative_path"]
        payloads.append((CUDA + path, root / "cache/P042/cuda-download" / Path(path).name,
                         int(artifact["size"]), artifact["sha256"]))
    return payloads


def fetch_payload(url, target, size, digest):
    """锁定当前文件，复用已下载分片后以原子方式发布完整文件。"""
    cache = target.parent / ".parts" / target.name
    cache.mkdir(parents=True, exist_ok=True)
    offsets = list(range(0, size, WINDOW_BYTES))
    parts = [cache / str(start) for start in offsets]
    spec = [(url, size, start, min(start + WINDOW_BYTES, size) - 1, part)
            for start, part in zip(offsets, parts)]
    with (cache / ".lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        with ThreadPoolExecutor(max_workers=16) as pool:
            list(pool.map(lambda args: download_piece(*args), spec))
        return assemble(parts, target, size, digest)


def main():
    """在限定并发下续传，生成后续复现所需的来源及摘要记录。"""
    root = Path(os.environ["EW_ROOT"])
    manifest = []
    payloads = select_payloads(root, sys.argv[1])
    for url, target, size, digest in payloads:
        actual = fetch_payload(url, target, size, digest)
        item = {"source": url, "path": str(target.relative_to(root)), "bytes": size,
                "sha256": actual, "published_sha256": digest}
        print(json.dumps(item), flush=True)
        manifest.append(item)
    result = Path(os.environ["EW_RUN_DIR"]) / "payloads.json"
    result.write_text(json.dumps(manifest, indent=2) + "\n")


if __name__ == "__main__":
    main()
