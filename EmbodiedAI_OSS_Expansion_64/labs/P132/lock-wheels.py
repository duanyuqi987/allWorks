"""从已校验的上游 uv.lock 加载 Linux Python 3.12 需要的发行 wheels。"""

from collections import deque
import json
from pathlib import Path
import sys
import tomllib
from urllib.parse import unquote

from packaging.markers import Marker
from packaging.tags import sys_tags
from packaging.utils import parse_wheel_filename


def active_dependencies(package, extras):
    """按当前解释器筛选依赖及本次启用的可选组。"""
    rows = list(package.get("dependencies", ()))
    for extra in extras:
        rows.extend(package.get("optional-dependencies", {}).get(extra, ()))
    return [item for item in rows if "marker" not in item or Marker(item["marker"]).evaluate()]


def required_packages(packages):
    """从 ros-mcp 项目的工具依赖和 pytest 出发遍历锁定依赖图。"""
    pending = deque(active_dependencies(packages["ros-mcp"], ()) + [{"name": "pytest"}])
    visited = set()
    names = set()
    while pending:
        item = pending.popleft()
        name = item["name"]
        extras = tuple(sorted(item.get("extra", ())))
        if (name, extras) in visited:
            continue
        visited.add((name, extras))
        names.add(name)
        pending.extend(active_dependencies(packages[name], extras))
    return [packages[name] for name in sorted(names)]


def wheel_entry(package, ranks):
    """为当前解释器选择最匹配的固定 wheel 并保留官方原始摘要。"""
    ranked = []
    for wheel in package.get("wheels", ()):
        path = unquote(wheel["url"].rsplit("/", 1)[-1])
        _, _, _, compatible_tags = parse_wheel_filename(path)
        matches = [ranks[tag] for tag in compatible_tags if tag in ranks]
        if matches:
            ranked.append((min(matches), path, wheel))
    if not ranked:
        raise ValueError(f"未找到适用的固定 wheel，{package['name']}")
    _, _, selected = min(ranked)
    algorithm, digest = selected["hash"].split(":", 1)
    assert algorithm == "sha256"
    requirement = f"{package['name']}=={package['version']}"
    return {"requirement": requirement, "size": selected["size"], "download_info": {
        "url": selected["url"], "archive_info": {"hashes": {"sha256": digest}},
    }}


def main():
    """保存给公共下载器使用的 wheel 计划和离线安装锁。"""
    path, destination, lock = (Path(value) for value in sys.argv[1:])
    rows = tomllib.loads(path.read_text())["package"]
    packages = {row["name"]: row for row in rows}
    assert len(rows) == len(packages)
    entries = required_packages(packages)
    ranks = {tag: i for i, tag in enumerate(sys_tags())}
    plan = sorted((wheel_entry(entry, ranks) for entry in entries), key=lambda item: -item["size"])
    destination.write_text(json.dumps({"install": plan}, indent=2) + "\n")
    lines = []
    for item in sorted(plan, key=lambda item: item["requirement"]):
        digest = item["download_info"]["archive_info"]["hashes"]["sha256"]
        lines.append(f"{item['requirement']} --hash=sha256:{digest}\n")
    lock.write_text("".join(lines))
    print(f"{len(plan)} wheels, {sum(wheel['size'] for wheel in plan)} bytes")


if __name__ == "__main__":
    main()
