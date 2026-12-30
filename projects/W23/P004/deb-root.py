#!/usr/bin/python3
"""按现有 APT 索引的文件摘要提取用户态依赖。"""

import argparse
import hashlib
from pathlib import Path
import shlex
import subprocess
from urllib.parse import urlsplit


def verified_download(url, path, size, checksum):
    """下载公开 Ubuntu 文件，只有长度和摘要相符才收录。"""
    algorithm, expected = checksum.split(":", maxsplit=1)
    temp = path.with_suffix(path.suffix + ".partial")
    if path.is_file() and path.stat().st_size == size:
        if hashlib.new(algorithm.lower(), path.read_bytes()).hexdigest() == expected:
            return
    pool_path = urlsplit(url).path
    mirrors = (f"https://archive.ubuntu.com{pool_path}", f"https://security.ubuntu.com{pool_path}", url)
    for mirror in dict.fromkeys(mirrors):
        result = subprocess.run(["curl", "-fsSL", "--max-time", "90", "-o", temp, mirror])
        if result.returncode == 0 and temp.stat().st_size == size:
            if hashlib.new(algorithm.lower(), temp.read_bytes()).hexdigest() == expected:
                temp.replace(path)
                print(expected, path, flush=True)
                return
    raise RuntimeError(f"download did not match APT metadata: {path.name}")


def main():
    """将请求的软件包解包到工作区子目录，保留已验真的 .deb。"""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("download_dir", type=Path)
    parser.add_argument("packages", nargs="+")
    args = parser.parse_args()
    args.download_dir.mkdir(parents=True, exist_ok=True)
    meta = subprocess.check_output(["apt-get", "--print-uris", "download", *args.packages], text=True)
    for line in meta.splitlines():
        url, filename, size, digest = shlex.split(line)
        if Path(filename).name != filename:
            raise ValueError(f"invalid APT filename: {filename}")
        destination = args.download_dir / filename
        verified_download(url, destination, int(size), digest)
        subprocess.run(["dpkg-deb", "-x", destination, args.root], check=True)


if __name__ == "__main__":
    main()
