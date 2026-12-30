#!/usr/bin/env bash
set -euo pipefail
root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd -P)
export EW_ROOT="$root"
cd -- "$EW_ROOT" || exit 2
mkdir -p inputs state upstream envs cache assets projects runs integration reports docs tools
/usr/bin/python3 -I - "$EW_ROOT" <<'PY'
import csv
import hashlib
import json
import re
import stat
import sys
import tempfile
import zipfile
from pathlib import Path, PurePosixPath

root = Path(sys.argv[1]).resolve(strict=True)
inputs = root / "inputs"
archive = inputs / "具身智能全栈_95个项目实战代码学习包_48周.zip"
package = "EmbodiedAI_95_Labs_48Weeks"
expected = "ddc58967c7e7c42e9146ce70ad07967a578a6175d3cdf29c1da93f919b332461"
if hashlib.sha256(archive.read_bytes()).hexdigest() != expected:
    raise SystemExit("ZIP SHA-256 mismatch")

with zipfile.ZipFile(archive) as bundle:
    entries = bundle.infolist()
    names = [entry.filename for entry in entries]
    if len(set(names)) != len(names):
        raise SystemExit("duplicate ZIP entries")
    for entry in entries:
        name = PurePosixPath(entry.filename)
        if (not name.parts or name.parts[0] != package or ".." in name.parts
                or '\\' in entry.filename or stat.S_ISLNK(entry.external_attr >> 16)):
            raise SystemExit(f"invalid ZIP entry: {entry.filename}")
    if not (inputs / package).exists():
        with tempfile.TemporaryDirectory(prefix=".extract-", dir=inputs) as tmp:
            bundle.extractall(tmp)
            (Path(tmp) / package).rename(inputs / package)

    def read(relative_path):
        """读取与原 ZIP 一致的课程清单或周文件。"""
        source = bundle.read(f"{package}/{relative_path}")
        local = (inputs / package / relative_path).read_bytes()
        if source != local:
            raise SystemExit(f"course input changed: {relative_path}")
        return source.decode("utf-8-sig")

    items = json.loads(read("manifest.json"))["projects"]
    rows = list(csv.DictReader(read("PROJECT_INDEX.csv").splitlines()))
    projects = {f"P{item['id']:03d}": item for item in items}
    index = {row["ID"]: row for row in rows}
    valid_ids = {f"P{i:03d}" for i in range(1, 96)}
    assert len(items) == len(rows) == 95 and set(projects) == set(index) == valid_ids
    assert len({item["repo"].lower() for item in items}) == 95
    queue = []
    for number in range(1, 49):
        week = f"W{number:02d}"
        weekly = read(f"weeks/{week}/README.md")
        ordered = re.findall(r"^- \[(P\d{3})\b", weekly, re.MULTILINE)
        assigned = {key for key, item in projects.items() if item["week"] == number}
        assert len(ordered) == len(assigned) and set(ordered) == assigned, week
        for key in ordered:
            item, row = projects[key], index[key]
            assert (week, item["repo"], item["path"]) == (row["Week"], row["Repo"], row["Path"])
            assert re.fullmatch(r"https://github\.com/[\w.-]+/[\w.-]+", item["repo"]), key
            queue.append("\t".join((week, key, item["repo"] + ".git", item["path"])))
    assert len(queue) == 95
    queue_file = root / "state" / "queue.tsv"
    queue_data = "week\tproject\turl\tcourse_path\n" + "\n".join(queue) + "\n"
    if queue_file.exists() and queue_file.read_text(encoding="utf-8") != queue_data:
        raise SystemExit("existing queue does not match the source curriculum")
    if not queue_file.exists():
        with queue_file.open("x", encoding="utf-8") as out:
            out.write(queue_data)
    print("48 weeks, 95 unique project IDs and upstream URLs")
PY
