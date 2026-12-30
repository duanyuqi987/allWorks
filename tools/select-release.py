#!/usr/bin/python3
"""选择已验证下载的稳定发行版，保留初始 checkout 记录。"""

import argparse
from datetime import datetime
import json
from pathlib import Path
import re
import subprocess


ROOT = Path(__file__).resolve().parents[1]


def main():
    """校验远端提交、现有快照以及下载记录，再更新项目当前锁。"""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("week")
    parser.add_argument("project")
    parser.add_argument("tag")
    parser.add_argument("commit")
    parser.add_argument("run", type=Path)
    arguments = parser.parse_args()
    if not (re.fullmatch(r"W\d{2}", arguments.week)
            and re.fullmatch(r"P\d{3}", arguments.project)
            and re.fullmatch(r"v?[A-Za-z0-9][A-Za-z0-9._-]*", arguments.tag)
            and re.fullmatch(r"[a-f0-9]{40}", arguments.commit)):
        parser.error("invalid project or release")
    directory = Path("projects", arguments.week, arguments.project)
    status = ROOT / directory / "status.json"
    if status.is_file() and json.loads(status.read_text()).get("official") == "passed":
        raise SystemExit("refusing to replace an already reproduced checkout")
    checkout = ROOT / directory / "checkout.json"
    record = json.loads(checkout.read_text())
    run = (ROOT / arguments.run).resolve()
    if run.parent != ROOT / "runs" / arguments.week / arguments.project:
        raise SystemExit("download proof is outside this project's run directory")
    updated = Path("upstream", arguments.week, f"{arguments.project}-{arguments.tag.lstrip('v')}")
    repo = ROOT / updated
    validate_release(repo, run, record, arguments.commit)
    initial = ROOT / directory / "checkout-initial.json"
    if not initial.exists():
        with initial.open("x") as stream:
            stream.write(checkout.read_text())
    record.update(
        ref="refs/tags/" + arguments.tag, commit=arguments.commit, repo_path=str(updated),
        run=str(run.relative_to(ROOT)), selection="与此项目发行包对应的稳定标签，初始源码快照已保留",
        remote_refs=f"{arguments.commit}\trefs/tags/{arguments.tag}",
        checked_at=datetime.now().astimezone().isoformat(timespec="seconds"),
    )
    temporary = checkout.with_suffix(".tmp")
    temporary.write_text(json.dumps(record, indent=2, ensure_ascii=False) + "\n")
    temporary.replace(checkout)
    print(repository_result(updated, arguments.commit))


def validate_release(repo, run, record, commit):
    """确认实地 Git 身份和成功退出的获取命令。"""
    origin = subprocess.check_output(["git", "-C", repo, "remote", "get-url", "origin"], text=True).strip()
    head = subprocess.check_output(["git", "-C", repo, "rev-parse", "HEAD"], text=True).strip()
    if origin != record["url"] or head != commit:
        raise SystemExit("release origin or commit does not match")
    if (run / "exit-code.txt").read_text().strip() != "0" or commit not in (run / "stdout.log").read_text():
        raise SystemExit("release has no successful fetch proof")


def repository_result(repo, commit):
    """输出选定的源码路径和提交。"""
    return f"{repo} {commit}"


if __name__ == "__main__":
    main()
