"""从 Ubisoft 官方锁定 ZIP 中获取一段原始 LAFAN1 行走数据。"""

import hashlib
import io
import json
import os
import urllib.request
import zipfile
from pathlib import Path, PurePosixPath


REV = "94084601bacdf9cc3764b5c73daaeccae6035fac"
REPO = "ubisoft/ubisoft-laforge-animation-dataset"
ARCHIVE = f"https://media.githubusercontent.com/media/{REPO}/{REV}/lafan1/lafan1.zip"
EXPECTED_ARCHIVE_BYTES = 144051503
BLOCK_BYTES = 1024 * 1024
RUN = Path(os.environ["EW_RUN_DIR"])
ASSET = Path(os.environ["EW_ROOT"]) / "assets/P025/walk/walk1_subject1.bvh"


class RangeReader(io.RawIOBase):
    """供标准 zipfile 按需读取远端归档的文件接口。"""

    def __init__(self):
        self.position = 0
        self.blocks = {}

    def seekable(self):
        return True

    def tell(self):
        return self.position

    def seek(self, offset, whence=0):
        """模仿二进制文件的定位，拒绝负偏移。"""
        base = (0, self.position, EXPECTED_ARCHIVE_BYTES)[whence]
        if base + offset < 0:
            raise OSError("negative archive offset")
        self.position = base + offset
        return self.position

    def block(self, index):
        """取得一个范围，并核对响应中的精确字节区间。"""
        if index in self.blocks:
            return self.blocks[index]
        start = index * BLOCK_BYTES
        end = min(start + BLOCK_BYTES, EXPECTED_ARCHIVE_BYTES) - 1
        request = urllib.request.Request(
            f"{ARCHIVE}?course_block={index}",
            headers={"Range": f"bytes={start}-{end}", "Accept-Encoding": "identity"},
        )
        with urllib.request.urlopen(request, timeout=45) as result:
            assert result.status == 206
            assert result.headers["Content-Range"] == f"bytes {start}-{end}/{EXPECTED_ARCHIVE_BYTES}"
            payload = result.read(end - start + 2)
        assert len(payload) == end - start + 1
        self.blocks[index] = payload
        return payload

    def read(self, size=-1):
        """拼接覆盖所需区间的缓存块并推进偏移。"""
        end = EXPECTED_ARCHIVE_BYTES if size < 0 else min(
            EXPECTED_ARCHIVE_BYTES, self.position + size,
        )
        chunks = []
        while self.position < end:
            block, skip = divmod(self.position, BLOCK_BYTES)
            take = min(BLOCK_BYTES - skip, end - self.position)
            chunks.append(self.block(block)[skip:skip + take])
            self.position += take
        return b"".join(chunks)


def main():
    """让 zipfile 校验原成员的 CRC，并记录导出数据摘要。"""
    reader = RangeReader()
    with zipfile.ZipFile(reader) as archive:
        entries = [entry for entry in archive.infolist() if PurePosixPath(entry.filename).name == ASSET.name]
        assert len(entries) == 1 and 10_000 < entries[0].file_size < 16 * 1024 * 1024
        entry = entries[0]
        content = archive.read(entry)
    assert content.startswith(b"HIERARCHY")
    output = RUN / ASSET.name
    output.write_bytes(content)
    ASSET.parent.mkdir(parents=True, exist_ok=True)
    output.replace(ASSET)
    record = {
        "commit": REV, "archive_url": ARCHIVE, "archive_expected_size": EXPECTED_ARCHIVE_BYTES,
        "member": entry.filename, "member_crc32": f"{entry.CRC:08x}",
        "bytes": len(content), "sha256": hashlib.sha256(content).hexdigest(),
        "fetched_blocks": len(reader.blocks), "source_license": "CC-BY-NC-ND-4.0",
    }
    (RUN / "input.json").write_text(json.dumps(record, indent=2) + "\n")
    print(json.dumps(record))


if __name__ == "__main__":
    main()
