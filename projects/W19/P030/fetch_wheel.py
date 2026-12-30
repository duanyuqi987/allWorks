"""按区间获取固定的 ONNX 测试工具轮包并核对发行摘要。"""

import hashlib
import os
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path


NAME = "onnx-1.20.1-cp312-abi3-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl"
URL = "https://files.pythonhosted.org/packages/fb/71/d3fec0dcf9a7a99e7368112d9c765154e81da70fcba1e3121131a45c245b/" + NAME
DIGEST = "9336b6b8e6efcf5c490a845f6afd7e041c89a56199aeda384ed7d58fb953b080"
SIZE = 17510450
BLOCK = 2 * 1024 * 1024


def fetch(start):
    """下载并校验所请求字节区间，失效链接有限重试。"""
    end = min(start + BLOCK, SIZE) - 1
    for attempt in range(3):
        req = urllib.request.Request(f"{URL}?part={start}&attempt={attempt}", headers={"Range": f"bytes={start}-{end}"})
        try:
            with urllib.request.urlopen(req, timeout=24) as response:
                if response.status == 206 and response.headers["Content-Range"] == f"bytes {start}-{end}/{SIZE}":
                    chunk = response.read()
                    if len(chunk) == end - start + 1:
                        return chunk
        except OSError:
            if attempt == 2:
                raise
    raise OSError(f"unable to fetch range {start}-{end}")


if __name__ == "__main__":
    wheel = Path(os.environ["EW_ROOT"]) / "cache/P030" / NAME
    if not wheel.exists() or hashlib.sha256(wheel.read_bytes()).hexdigest() != DIGEST:
        with ThreadPoolExecutor(max_workers=6) as workers:
            data = b"".join(workers.map(fetch, range(0, SIZE, BLOCK)))
        if hashlib.sha256(data).hexdigest() != DIGEST:
            raise ValueError("ONNX wheel digest mismatch")
        temp = wheel.with_suffix(".tmp")
        temp.write_bytes(data)
        temp.replace(wheel)
    print(wheel)
