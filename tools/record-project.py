#!/usr/bin/python3
"""核对本项目新鲜证据并写入通过阶段与 Markdown 入口。"""

import argparse
from datetime import datetime
import json
from pathlib import Path
import re


ROOT = Path(__file__).resolve().parents[1]
PHASES = {
    "environment": ("环境", ("python.txt", "pip-freeze.txt", "binaries.sha256", "stdout.log")),
    "official": ("官方案例", ("metrics.json", "stdout.log", "stderr.log")),
    "upstream_tests": ("上游测试", ("stdout.log", "stderr.log")),
    "automation": ("课程断言", ("metrics.json", "stdout.log", "stderr.log")),
}


def evidence_for_run(relative, week, project, commit, choices):
    """检查运行目录、命令、退出码、选定提交和实测产物。"""
    run = (ROOT / relative).resolve()
    if run.parent != ROOT / "runs" / week / project:
        raise ValueError(f"outside project run directory: {run}")
    if (run / "commit.txt").read_text().strip() != commit:
        raise ValueError(f"run commit differs: {run}")
    exit_code = run / "exit-code.txt"
    if exit_code.read_text().strip() != "0":
        raise ValueError(f"run did not pass: {run}")
    artifact = next(run / name for name in choices if (run / name).is_file() and (run / name).stat().st_size > 0)
    return [str(p.relative_to(ROOT)) for p in [exit_code, run / "argv.sh", artifact]]


def atomic_write(path, content):
    """将完整 JSON 发布给周报读取器。"""
    data = path.with_suffix(".pending")
    data.write_text(json.dumps(content, ensure_ascii=False, indent=2) + "\n")
    data.replace(path)


def evidence_section(path, evidence):
    """在原项目复现文档保留已有说明并附最新测量入口。"""
    title = "## 本次验收证据"
    lines = [title, "", "| 阶段 | 命令 | 输出 | 退出码 |", "| --- | --- | --- | --- |"]
    for phase, (label, _) in PHASES.items():
        if phase not in evidence:
            continue
        paths = evidence[phase]
        lines.append(f"| {label} | [命令](../../../{paths[1]}) | [输出](../../../{paths[2]}) | [退出码](../../../{paths[0]}) |")
    body = path.read_text().split("\n" + title, maxsplit=1)[0].rstrip()
    path.write_text(body + "\n\n" + "\n".join(lines) + "\n")


def main():
    """接受指定运行，写全各阶段状态与实际环境锁定。"""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("week")
    parser.add_argument("project")
    parser.add_argument("--summary", required=True)
    parser.add_argument("--runtime", required=True)
    parser.add_argument("--mode", choices=["cpu", "cuda", "simulator", "local_service", "firmware_build"], required=True)
    parser.add_argument("--no-upstream", action="store_true")
    for phase in PHASES:
        parser.add_argument("--" + phase.replace("_", "-"), required=phase != "upstream_tests")
    args = parser.parse_args()
    if not re.fullmatch(r"W\d{2}", args.week) or not re.fullmatch(r"P\d{3}", args.project):
        parser.error("invalid course week or project")
    if args.no_upstream == bool(args.upstream_tests):
        parser.error("provide an upstream test or mark the lack of a separate suite")
    directory = ROOT / "projects" / args.week / args.project
    checkout = json.loads((directory / "checkout.json").read_text())
    commit = checkout["commit"]
    evidence = {name: [str((directory / filename).relative_to(ROOT))]
                for name, filename in (("checkout", "checkout.json"), ("analysis", "source.md"))}
    for phase, (_, choices) in PHASES.items():
        value = getattr(args, phase)
        if value:
            evidence[phase] = evidence_for_run(value, args.week, args.project, commit, choices)
    if args.no_upstream:
        evidence["upstream_tests"] = [str((directory / "source.md").relative_to(ROOT))]
    for name in ("source.md", "reproduction.md"):
        if not (directory / name).is_file():
            raise SystemExit(f"write {name} first")
    status = dict(week=args.week, project=args.project, commit=commit, official_mode=args.mode,
                  summary=args.summary, blockers=[], evidence=evidence)
    status.update({phase: "passed" for phase in evidence})
    if args.no_upstream:
        status["upstream_tests"] = "not_applicable"
    lock = dict(week=args.week, project=args.project, commit=commit, host="Ubuntu 22.04.5 x86_64",
                mode=args.mode, upstream=checkout["url"], source_ref=checkout["ref"],
                runtime=args.runtime, environment_evidence=evidence["environment"][-1],
                checked_at=datetime.now().astimezone().isoformat(timespec="seconds"))
    if checkout.get("repo_path"):
        lock["repo_path"] = checkout["repo_path"]
    evidence_section(directory / "reproduction.md", {k:v for k,v in evidence.items() if k != "upstream_tests" or not args.no_upstream})
    atomic_write(directory / "lock.json", lock)
    atomic_write(directory / "status.json", status)
    print(f"{args.week} {args.project} {commit[:12]}")


if __name__ == "__main__":
    main()
