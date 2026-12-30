"""从公开发行元数据生成 ROSA 私有运行锁，复用摘要一致的本机 wheel。"""

from hashlib import file_digest
import json
from pathlib import Path
import sys
from urllib.parse import unquote, urlparse


def matching_cache(roots, name, digest):
    """当命中同名 wheel 时验证摘要；只信任该文件的公开校验值。"""
    for root in roots:
        candidate = root / name
        if candidate.is_file():
            with candidate.open("rb") as stream:
                if file_digest(stream, "sha256").hexdigest() == digest:
                    return candidate
    return None


def prepare(rows, roots):
    """按确切归档分出复用与仍需下载的依赖包。"""
    fetch, require, reuse = [], [], {}
    for item in rows:
        info, metadata = item["download_info"], item["metadata"]
        url = urlparse(info["url"])
        wheel = unquote(Path(url.path).name)
        digest = info["archive_info"]["hashes"]["sha256"]
        pinned = f"{metadata['name']}=={metadata['version']}"
        require.append(f"{pinned} --hash=sha256:{digest}")
        local = matching_cache(roots, wheel, digest)
        if local is not None:
            reuse[wheel] = str(local)
        elif url.scheme == "https" and url.netloc == "files.pythonhosted.org":
            fetch.append(item)
        else:
            raise ValueError(f"没有可使用的公开发行包，{wheel}")
    return fetch, require, reuse


def main():
    """保留依赖归档选择、安装摘要和复用路径。"""
    report = Path(sys.argv[1])
    entries = json.loads(report.read_text())["install"]
    roots = [Path("assets") / name for name in ("P132", "P099", "P133")]
    fetch, require, reuse = prepare(entries, roots)
    target = Path("envs/P133")
    (target / "wheel-plan.json").write_text(json.dumps({"install": fetch}, indent=2) + "\n")
    (target / "reused-wheels.json").write_text(json.dumps(reuse, indent=2) + "\n")
    Path("labs/P133/wheels.lock").write_text("\n".join(sorted(require, key=str.lower)) + "\n")
    print(f"{len(require)} locked, {len(reuse)} reused, {len(fetch)} public downloads")


if __name__ == "__main__":
    main()
