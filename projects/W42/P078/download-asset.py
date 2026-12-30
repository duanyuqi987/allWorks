import argparse
import hashlib
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.request import Request, urlopen

CHUNK_SIZE = 8 * 1024 * 1024


# 保留已完成的片段，核对服务端范围和片段长度后才允许合并。
def transfer_chunk(url, path, start, stop, size):
    count = stop - start + 1
    if path.is_file() and path.stat().st_size == count:
        return
    header = f"bytes {start}-{stop}/{size}"
    separator = "&" if "?" in url else "?"
    address = f"{url}{separator}range_start={start}"
    request = Request(address, headers={"Range": f"bytes={start}-{stop}"})
    temp = path.with_suffix(".part")
    with urlopen(request, timeout=55) as response, temp.open("wb") as output:
        if response.status != 206 or response.headers.get("Content-Range") != header:
            raise RuntimeError(f"远端未返回所需范围 {header}")
        while block := response.read(256 * 1024):
            output.write(block)
    if temp.stat().st_size != count:
        raise RuntimeError(f"片段有截断 {header}")
    temp.replace(path)
    print(header, flush=True)


# 片段顺序由起始字节确定，完整档案经过发布端摘要校验后才落到最终路径。
def merge_chunks(parts, output, algorithm, expected_digest):
    digest = hashlib.new(algorithm)
    temp = output.with_suffix(output.suffix + ".assembled")
    with temp.open("wb") as merged:
        for part in parts:
            with part.open("rb") as fragment:
                while block := fragment.read(256 * 1024):
                    digest.update(block)
                    merged.write(block)
    if digest.hexdigest() != expected_digest:
        raise RuntimeError(f"{algorithm} 不符，实际为 {digest.hexdigest()}")
    temp.replace(output)
    print(output, algorithm, digest.hexdigest())


# 读取固定的公开下载地址、字节数和摘要，限制并行连接数。
def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("url")
    parser.add_argument("output", type=Path)
    parser.add_argument("size", type=int)
    parser.add_argument("algorithm", choices=("md5", "sha256"))
    parser.add_argument("digest")
    parser.add_argument("--workers", type=int, choices=range(1, 9), default=6)
    args = parser.parse_args()
    directory = args.output.with_suffix(args.output.suffix + ".chunks")
    directory.mkdir(parents=True, exist_ok=True)
    offsets = range(0, args.size, CHUNK_SIZE)
    parts = [directory / str(start) for start in offsets]
    with ThreadPoolExecutor(max_workers=args.workers) as executor:
        pending = [executor.submit(transfer_chunk, args.url, part, start,
                                   min(start + CHUNK_SIZE, args.size) - 1, args.size)
                   for start, part in zip(offsets, parts)]
        for result in pending:
            result.result()
    merge_chunks(parts, args.output, args.algorithm, args.digest)


if __name__ == "__main__":
    main()
