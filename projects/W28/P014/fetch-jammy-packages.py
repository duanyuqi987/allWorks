from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path
import os
import re
import shlex
import subprocess
import sys
from urllib.parse import unquote, urlsplit


def cached_hashes(directory):
    """Read known package digests from the signature-verified Ubuntu indexes."""
    catalog = {}
    for file in sorted(directory.glob("*_Packages")):
        for record in file.read_text().split("\n\n"):
            filename = re.search(r"(?m)^Filename: (\S+)$", record)
            digest = re.search(r"(?m)^SHA256: ([a-f0-9]{64})$", record)
            if filename and digest:
                catalog[filename.group(1)] = digest.group(1)
    return catalog


def matches(path, size, digest):
    """Confirm size and SHA-256 before reusing a downloaded package."""
    return path.is_file() and path.stat().st_size == size and sha256(path.read_bytes()).hexdigest() == digest


def download_package(entry):
    """Download one package only from Ubuntu package mirrors and verify content."""
    (url, name, size, _), directory, catalog = entry
    path = unquote(urlsplit(url).path).removeprefix("/ubuntu/")
    assert path.startswith("pool/") and "/" not in name and name.endswith(".deb")
    digest = catalog[path]
    size = int(size)
    target = directory / name
    if matches(target, size, digest):
        return target
    temporary = target.with_suffix(".incoming")
    for mirror in ("https://mirrors.aliyun.com/ubuntu", "https://archive.ubuntu.com/ubuntu", "https://security.ubuntu.com/ubuntu"):
        remote = mirror + urlsplit(url).path.removeprefix("/ubuntu")
        result = subprocess.run(["curl", "-fsSL", "--max-time", "12", "--output", str(temporary), remote], capture_output=True)
        if result.returncode == 0 and matches(temporary, size, digest):
            temporary.replace(target)
            return target
    temporary.unlink(missing_ok=True)
    raise ValueError(f"no verified download for {name}")


root = Path(os.environ["EW_ROOT"]) / "cache" / "P014" / "apt-plan"
directory = root / "debs"
directory.mkdir(parents=True, exist_ok=True)
catalog = cached_hashes(root / "lists")
uris = [shlex.split(line) for line in Path(sys.argv[1]).read_text().splitlines() if line.startswith("'https://")]
assert len(uris) > 100, "APT did not return a complete package plan"
results = []
with ThreadPoolExecutor(max_workers=6) as workers:
    for package in workers.map(download_package, ((entry, directory, catalog) for entry in uris)):
        results.append(f"{sha256(package.read_bytes()).hexdigest()}  {package.name}")
        print(f"verified {package.name}", flush=True)
lock = Path(os.environ["EW_RUN_DIR"]) / "packages.sha256"
lock.write_text("\n".join(results) + "\n")
print(f"verified_packages={len(results)}")
