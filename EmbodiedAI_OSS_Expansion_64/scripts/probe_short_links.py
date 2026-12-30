#!/usr/bin/python3
"""逐条核对原始短链，保留 HTTP 状态和实际跳转证据。"""

from concurrent.futures import ThreadPoolExecutor
import csv
from datetime import datetime
import json
from pathlib import Path
import re
import subprocess
from urllib.parse import urlsplit

INVENTORY = Path(__file__).resolve().parents[1] / "inventory"
SHORT = re.compile(r"https://t\.co/[A-Za-z0-9]+")


def probe(url, head):
    """只请求公开短链，读取响应头，不自动去往落点。"""
    flags = ["--head"] if head else []
    result = subprocess.run(
        ["curl", "-sS", "--proto", "=https", "--connect-timeout", "5", "--max-time", "12",
         "--dump-header", "-", "--output", "/dev/null", "--max-filesize", "200000", *flags, url],
        text=True, capture_output=True, timeout=15,
    )
    statuses = re.findall(r"(?m)^HTTP/\S+ (\d{3})[^\n]*", result.stdout)
    locations = re.findall(r"(?im)^location:\s*([^\r\n]+)", result.stdout)
    return {"http": int(statuses[-1]) if statuses else None,
            "location": locations[-1].strip() if locations else None, "curl_exit": result.returncode}


def resolve(url):
    """保存首发与必要重试的结果，仅接受无凭据的 HTTPS GitHub 地址。"""
    if not SHORT.fullmatch(url):
        raise ValueError(f"invalid short URL: {url}")
    attempts = [probe(url, head=True)]
    if not attempts[-1]["location"]:
        attempts.append(probe(url, head=False))
    landed = attempts[-1]["location"]
    owner_repo = None
    if landed:
        target = urlsplit(landed)
        items = target.path.strip("/").split("/")
        if target.scheme == "https" and target.netloc.lower() == "github.com" and len(items) >= 2:
            root = "/".join(items[:2]).removesuffix(".git")
            if re.fullmatch(r"[A-Za-z0-9_-][A-Za-z0-9_.-]*/[A-Za-z0-9_-][A-Za-z0-9_.-]*", root):
                owner_repo = root
    return url, {"attempts": attempts, "owner_repo": owner_repo,
                 "checked_at": datetime.now().astimezone().isoformat(timespec="seconds")}


def main():
    """每次重跑复用已观察到的公开落点，补查暂缺记录。"""
    with (INVENTORY / "incoming.tsv").open() as stream:
        urls = list(dict.fromkeys(row["short_url"] for row in csv.DictReader(stream, delimiter="\t")))
    path = INVENTORY / "short_link_evidence.json"
    record = json.loads(path.read_text()) if path.exists() else {}
    missing = [url for url in urls if not record.get(url, {}).get("owner_repo")]
    with ThreadPoolExecutor(max_workers=10) as pool:
        for url, data in pool.map(resolve, missing):
            record[url] = data
            temporary = path.with_suffix(".new")
            temporary.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n")
            temporary.replace(path)
    print(f"原始短链 {len(urls)}，本机观察到 GitHub 落点 {sum(bool(item['owner_repo']) for item in record.values())}")


if __name__ == "__main__":
    main()
