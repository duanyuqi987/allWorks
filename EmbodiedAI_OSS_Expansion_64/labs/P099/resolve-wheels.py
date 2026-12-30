"""保存 Genesis CPU 依赖的兼容公开 wheel 元数据。"""

from concurrent.futures import ThreadPoolExecutor
import json
from os import environ
from pathlib import Path
import subprocess
import sys

from packaging.tags import sys_tags
from packaging.utils import parse_wheel_filename


def read_release(spec):
    """以压缩响应和有限重试读取一个固定 PyPI 发行。"""
    name, version = spec.split("==")
    url = f"https://pypi.org/pypi/{name}/{version}/json"
    args = ["curl", "--proto", "=https", "--fail", "--silent", "--show-error", "--compressed",
            "--connect-timeout", "7", "--max-time", "25", "--retry", "2", url]
    return json.loads(subprocess.check_output(args))


def resolve(spec, ranks):
    """在非撤回发行中选择当前 Python 标签排序最靠前的 wheel。"""
    choices = []
    for wheel in read_release(spec)["urls"]:
        if wheel["packagetype"] != "bdist_wheel" or wheel.get("yanked"):
            continue
        _, _, _, tags = parse_wheel_filename(wheel["filename"])
        compatible = [ranks[tag] for tag in tags if tag in ranks]
        if compatible:
            choices.append((min(compatible), wheel["filename"], wheel))
    if not choices:
        raise ValueError(f"没有兼容的发行文件 {spec}")
    _, _, chosen = min(choices)
    return {"requirement": spec, "size": chosen["size"], "download_info": {
        "url": chosen["url"], "archive_info": {"hashes": chosen["digests"]},
    }}


def main():
    """保留已核验条目，失败条目在单独文件中留证以便复查。"""
    specs = Path(sys.argv[1]).read_text().splitlines()
    ranks = {tag: index for index, tag in enumerate(sys_tags())}
    with ThreadPoolExecutor(max_workers=6) as pool:
        jobs = {spec: pool.submit(resolve, spec, ranks) for spec in specs if spec and not spec.startswith("#")}
    results, failed = [], {}
    for spec, job in jobs.items():
        try:
            results.append(job.result())
        except (OSError, ValueError, subprocess.SubprocessError) as exc:
            failed[spec] = str(exc)
    output = Path(environ["EW_RUN_DIR"])
    (output / "wheel-plan.json").write_text(json.dumps({"install": results}, indent=2) + "\n")
    (output / "failed.json").write_text(json.dumps(failed, ensure_ascii=False, indent=2) + "\n")
    print(f"{len(results)} compatible downloads, {len(failed)} metadata errors")
    if not results:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
