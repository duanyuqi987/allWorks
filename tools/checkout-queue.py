#!/usr/bin/python3
"""按课程队列依次获取上游源码并保留版本与退出码。"""

import argparse
import csv
from datetime import datetime
import fcntl
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile


ROOT = Path(__file__).resolve().parents[1]
PINS = {
    "P033": ("refs/tags/4.12.0", "49486f61fb25722cbcf586b7f4320921d46fb38e"),
    "P047": ("refs/tags/v0.19.0", "1e7b17438687a0b0c1e5a7187321ac7044afe275"),
}
SHA = re.compile(r"[0-9a-f]{40}")
ENV = dict(os.environ, GIT_TERMINAL_PROMPT="0")


def git(*args, timeout=30):
    """用命令超时和禁用凭据提示防止队列卡住。"""
    return subprocess.run(["git", *args], env=ENV, text=True, timeout=timeout,
                          capture_output=True, check=True).stdout.strip()


def resolve(row):
    """从同一上游核对已选标签，或为后续分析固定远端默认分支快照。"""
    url = row["url"]
    if row["project"] in PINS:
        ref, commit = PINS[row["project"]]
        refs = git("ls-remote", url, ref, ref + "^{}")
        identifiers = {line.split()[1]: line.split()[0] for line in refs.splitlines()}
        if identifiers.get(ref + "^{}", identifiers.get(ref)) != commit:
            raise ValueError(f"tag commit changed: {ref}")
        return ref, commit, "课程指定发行版", refs
    refs = git("ls-remote", "--symref", url, "HEAD")
    ref = re.search(r"^ref: (refs/heads/[^\s]+)\s+HEAD$", refs, re.M)
    commit = re.search(r"^([0-9a-f]{40})\s+HEAD$", refs, re.M)
    if not ref or not commit:
        raise ValueError("remote HEAD is missing the branch or commit")
    return ref[1], commit[1], "默认分支源码快照，发行环境待按用例选定", refs


def existing(path, repo, url):
    """仅跳过版本和来源与真实 Git checkout 相符的已完成记录。"""
    if not path.is_file():
        return False
    data = json.loads(path.read_text())
    if data.get("repo_path"):
        repo = (ROOT / data["repo_path"]).resolve()
        if not repo.is_relative_to(ROOT / "upstream"):
            raise ValueError("checkout path is outside the upstream directory")
    return (data["status"] == "passed" and data["url"] == url
            and git("-C", str(repo), "remote", "get-url", "origin") == url
            and git("-C", str(repo), "rev-parse", "HEAD") == data["commit"])


def record(path, data):
    """原子更新当前结果，失败尝试仍保存在独立运行目录。"""
    with tempfile.NamedTemporaryFile("w", encoding="utf-8", dir=path.parent,
                                     delete=False) as stream:
        json.dump(data, stream, indent=2, ensure_ascii=False)
        stream.write("\n")
    os.replace(stream.name, path)


def fetch_command(week, project, ref, commit):
    """通过手册的证据采集入口执行已核对的单仓库下载。"""
    args = ["bash", str(ROOT / "tools/run-check.sh"), week, project, "fetch", "1250",
            "--", "bash", str(ROOT / "tools/fetch-one.sh"), week, project, ref, commit]
    completed = subprocess.run(args, env=ENV, text=True, capture_output=True)
    output = completed.stdout.strip()
    log = re.fullmatch(r"run=(.+) exit=(\d+)", output)
    run = str(Path(log[1]).relative_to(ROOT)) if log else ""
    if completed.returncode or not run:
        raise ValueError(f"fetch exit={completed.returncode} {run} {completed.stderr.strip()}")
    return run


def obtain(row, path, repo):
    """失败后对同一仓库重试一次，最终保存成功依据或恢复线索。"""
    errors = []
    for attempt in range(2):
        try:
            ref, commit, reason, refs = resolve(row)
            run = fetch_command(row["week"], row["project"], ref, commit)
            if not SHA.fullmatch(commit) or git("-C", str(repo), "rev-parse", "HEAD") != commit:
                raise ValueError("checkout HEAD differs from the requested commit")
            return dict(row, status="passed", ref=ref, commit=commit, selection=reason,
                        remote_refs=refs, run=run, previous_errors=errors)
        except (ValueError, subprocess.SubprocessError) as error:
            detail = getattr(error, "stderr", None) or str(error)
            errors.append(detail.strip()[-1500:])
    return dict(row, status="blocked", errors=errors)


def main():
    """串行处理课程路径并打印可监控的进度。"""
    parser = argparse.ArgumentParser()
    parser.add_argument("--project", help="只取一个项目，例如 P033")
    args = parser.parse_args()
    with (ROOT / "state/queue.tsv").open(encoding="utf-8") as stream:
        rows = list(csv.DictReader(stream, delimiter="\t"))
    selected = [row for row in rows if args.project in (None, row["project"])]
    if not selected:
        parser.error("课程队列中找不到该项目")
    failures = 0
    with (ROOT / "state/checkout-queue.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        for row in selected:
            suffix = Path(row["week"]) / row["project"]
            path = ROOT / "projects" / suffix / "checkout.json"
            repo = ROOT / "upstream" / suffix
            path.parent.mkdir(parents=True, exist_ok=True)
            if existing(path, repo, row["url"]):
                print(f"{suffix} verified existing", flush=True)
                continue
            data = obtain(row, path, repo)
            data["checked_at"] = datetime.now().astimezone().isoformat(timespec="seconds")
            record(path, data)
            failures += data["status"] != "passed"
            print(f"{suffix} {data['status']} {data.get('commit', '')}", flush=True)
    return int(failures > 0)


if __name__ == "__main__":
    raise SystemExit(main())
