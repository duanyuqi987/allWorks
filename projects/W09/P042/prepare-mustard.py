"""从官方 mustard0 压缩包读取最短 RGB-D 时序，并逐项校验原始成员。"""

import hashlib
import io
import json
import os
from concurrent.futures import ThreadPoolExecutor
from http.client import HTTPException
from pathlib import Path, PurePosixPath
import urllib.request
import zipfile
import zlib


URL = "https://drive.usercontent.google.com/download?id=1AwV9sESDKMgXGUu2n1o0Pc4x2JGYdVB3&export=download&confirm=t"
ARCHIVE_BYTES = 361834406
READ_CHUNK = 1024 * 1024


def download_range(start, stop):
    """读取一个有限区间，校验来源响应并重试临时中断。"""
    expected = f"bytes {start}-{stop}/{ARCHIVE_BYTES}"
    for attempt in range(5):
        address = f"{URL}&ew_zip={start}&retry={attempt}"
        request = urllib.request.Request(address, headers={"Range": f"bytes={start}-{stop}",
                                         "Accept-Encoding": "identity", "User-Agent": "Mozilla/5.0"})
        try:
            with urllib.request.urlopen(request, timeout=25) as response:
                if response.status != 206 or response.headers.get("Content-Range") != expected:
                    raise OSError(f"ZIP 区间不符：{expected}")
                data = response.read()
            if len(data) != stop - start + 1:
                raise OSError(f"ZIP 区间读取不完整：{expected}")
            return data
        except (OSError, HTTPException):
            if attempt == 4:
                raise


class DriveZip(io.RawIOBase):
    """可定位读取器。每次随机访问校验 Drive 返回的区间和长度。"""

    def __init__(self):
        self.position = 0
        self.retrieved_bytes = 0

    def tell(self):
        return self.position

    def seekable(self):
        return True

    def seek(self, offset, whence=io.SEEK_SET):
        """记录 ZIP 读取位置，未调用 read 前不发网络请求。"""
        base = (0, self.position, ARCHIVE_BYTES)[whence]
        if base + offset < 0:
            raise ValueError("ZIP 偏移不可为负")
        self.position = base + offset
        return self.position

    def read(self, size=-1):
        """读取区间，大尺寸成员拆成多个独立请求，以减少重试的数据量。"""
        available = max(0, ARCHIVE_BYTES - self.position)
        length = available if size < 0 else min(size, available)
        if not length:
            return b""
        limit = self.position + length
        if length <= READ_CHUNK:
            data = download_range(self.position, limit - 1)
        else:
            ranges = [(start, min(start + READ_CHUNK, limit) - 1)
                      for start in range(self.position, limit, READ_CHUNK)]
            with ThreadPoolExecutor(max_workers=6) as pool:
                data = b"".join(pool.map(lambda pair: download_range(*pair), ranges))
        self.position = limit
        self.retrieved_bytes += len(data)
        return data


def select_members(archive):
    """选择原始相邻两帧、相机内参、掩膜与网格附件。"""
    files = {name for name in archive.namelist() if not name.endswith("/")}
    first_rgb = sorted(name for name in files if name.startswith("mustard0/rgb/") and name.endswith(".png"))[:2]
    if len(first_rgb) != 2:
        raise ValueError("官方样例缺少至少两帧 RGB 数据")
    essential = {"mustard0/cam_K.txt", "mustard0/mesh/textured_simple.obj", *first_rgb}
    essential.update(name.replace("/rgb/", "/depth/") for name in first_rgb)
    essential.add(first_rgb[0].replace("/rgb/", "/masks/"))
    if essential - files:
        raise ValueError(f"官方样例缺少所需文件：{sorted(essential - files)}")
    chosen = essential | {name for name in files if name.startswith("mustard0/mesh/")}
    for name in first_rgb:
        ground_truth = f"mustard0/annotated_poses/{PurePosixPath(name).stem}.txt"
        if ground_truth in files:
            chosen.add(ground_truth)
    return first_rgb, sorted(chosen)


def main():
    """生成供官方 YcbineoatReader 使用的两帧目录和成员摘要。"""
    root = Path(os.environ["EW_ROOT"])
    directory = root / "assets/P042/mustard0-short"
    reader = DriveZip()
    members = []
    with zipfile.ZipFile(reader) as archive:
        first_rgb, names = select_members(archive)
        for name in names:
            path = PurePosixPath(name)
            if path.parts[0] != "mustard0" or ".." in path.parts:
                raise ValueError(f"不安全的 ZIP 路径：{name}")
            info = archive.getinfo(name)
            output = directory / name
            data = output.read_bytes() if output.is_file() else b""
            if not output.is_file() or len(data) != info.file_size or zlib.crc32(data) != info.CRC:
                data = archive.read(info)
                output.parent.mkdir(parents=True, exist_ok=True)
                output.write_bytes(data)
            members.append({"path": name, "bytes": len(data), "crc32": f"{info.CRC:08x}",
                            "sha256": hashlib.sha256(data).hexdigest()})
    result = {"source": URL, "archive_bytes": ARCHIVE_BYTES, "retrieved_bytes": reader.retrieved_bytes,
              "frames": first_rgb, "members": members}
    (Path(os.environ["EW_RUN_DIR"]) / "mustard-inputs.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
