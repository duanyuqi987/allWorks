#!/usr/bin/python3
"""按 pip 解析出的 PyPI 哈希续传发行 wheel，可在离线环境重装。"""

import argparse
from concurrent.futures import ThreadPoolExecutor
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import unquote, urlsplit
from urllib.request import urlopen


def wheel_info(item):
    """从解析报告取得公共发布地址、文件名和 SHA-256。"""
    info = item["download_info"]
    url = info["url"]
    parsed = urlsplit(url)
    name = unquote(Path(parsed.path).name)
    digest = info["archive_info"]["hashes"]["sha256"]
    if parsed.scheme != "https" or parsed.netloc != "files.pythonhosted.org":
        raise ValueError(f"pip did not resolve a public PyPI wheel: {name}")
    if not name.endswith(".whl") or not re.fullmatch(r"[0-9a-f]{64}", digest):
        raise ValueError(f"invalid wheel metadata: {name}")
    return url, name, digest


def size_of(url):
    """通过只读范围请求获取发布文件的总字节数。"""
    args = ["curl", "-fsS", "--proto", "=https", "--connect-timeout", "6", "--max-time", "15",
            "--range", "0-0", "--max-filesize", "1024", "--dump-header", "-", "-o", "/dev/null", url]
    result = subprocess.check_output(args, text=True)
    value = re.search(r"(?im)^content-range: bytes 0-0/(\d+)", result)
    if not value:
        raise ValueError("PyPI CDN did not return a file length")
    return int(value[1])


def fetch(item):
    """按已有续传工具固定文件大小和哈希，证据各自归档。"""
    url, name, digest = wheel_info(item)
    evidence = Path(os.environ["EW_RUN_DIR"]) / "wheels" / name
    evidence.mkdir(parents=True, exist_ok=True)
    script = Path(__file__).resolve().parents[2] / "tools/fetch-public-ranges.py"
    size = item.get("size") or size_of(url)
    command = [sys.executable, str(script), "--workers", "3", url, name, str(size), digest]
    result = subprocess.run(command, env=dict(os.environ, EW_RUN_DIR=str(evidence)), capture_output=True, text=True)
    lines = result.stdout.strip().splitlines()
    print(name, result.returncode, lines[-1] if lines else result.stderr[-280:], flush=True)
    return result.returncode


def released_wheel(requirement, platform_tags):
    """用 PyPI 发布元数据挑选当前解释器可以安装的 wheel。"""
    from packaging.utils import parse_wheel_filename

    name, version = requirement.split("==")
    if not re.fullmatch(r"[A-Za-z0-9._-]+", name) or not re.fullmatch(r"[A-Za-z0-9.+!-]+", version):
        raise ValueError(f"invalid PyPI version pin: {requirement}")
    with urlopen(f"https://pypi.org/pypi/{name}/{version}/json", timeout=18) as stream:
        metadata = json.load(stream)
    choices = []
    for item in metadata["urls"]:
        if item["packagetype"] != "bdist_wheel" or item.get("yanked"):
            continue
        _, _, _, tags = parse_wheel_filename(item["filename"])
        ranks = [platform_tags[t] for t in tags if t in platform_tags]
        if ranks:
            choices.append((min(ranks), item["filename"], item))
    if not choices:
        raise ValueError(f"no compatible PyPI wheel: {requirement}")
    _, _, chosen = min(choices)
    return {"size": chosen["size"], "download_info": {
        "url": chosen["url"], "archive_info": {"hashes": chosen["digests"]},
    }}


def read_releases(requirements):
    """按本机 Python 标签核验每个固定版本，避免用解析器整包下载。"""
    from packaging.tags import sys_tags
    supported = {tag: rank for rank, tag in enumerate(sys_tags())}
    requirements = [x.strip() for x in requirements.read_text().splitlines()
                    if x.strip() and not x.lstrip().startswith("#")]
    with ThreadPoolExecutor(max_workers=8) as pool:
        return list(pool.map(lambda req: released_wheel(req, supported), requirements))


def main():
    """只拉取 pip 已解析的 wheel，安装交给各项目的独立环境脚本。"""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--pypi", action="store_true", help="按固定的 name==version 读取官方发行元数据")
    args = parser.parse_args()
    plan = read_releases(args.input) if args.pypi else json.loads(args.input.read_text())["install"]
    with ThreadPoolExecutor(max_workers=8) as pool:
        results = list(pool.map(fetch, plan))
    return int(any(results))


if __name__ == "__main__":
    raise SystemExit(main())
