#!/usr/bin/python3
"""用真实工作区的源码、项目状态和证据更新学习路线进度。"""

from collections import Counter
import csv
from datetime import datetime
import json
from pathlib import Path
import re
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]
REPORTS = ROOT / "reports"
FIELDS = {
    "checkout": "源码",
    "environment": "环境",
    "analysis": "源码分析",
    "official": "官方案例",
    "upstream_tests": "上游测试",
    "automation": "课程自动化",
}
LABELS = {
    "passed": "通过",
    "failed": "失败",
    "blocked": "受阻",
    "pending": "待执行",
    "not_applicable": "无独立测试",
    "invalid": "证据有误",
}
RUNTIME_FIELDS = {"environment", "official", "upstream_tests", "automation"}
MODES = {
    "cpu": "CPU",
    "cuda": "CUDA",
    "simulator": "仿真",
    "local_service": "本地服务",
    "firmware_build": "固件构建",
}


def read_json(path):
    """读取已有阶段记录，尚未创建的文件视为待执行。"""
    return json.loads(path.read_text()) if path.is_file() else {}


def evidence_ok(paths):
    """验证工作区内的阶段证据，成功记录引用的退出码必须为零。"""
    resolved = [(ROOT / name).resolve() for name in paths]
    return bool(resolved) and all(
        p.is_relative_to(ROOT) and p.is_file() and p.stat().st_size > 0 for p in resolved
    ) and all(p.read_text().strip() == "0" for p in resolved if p.name == "exit-code.txt")


def validate_checkout(row, checkout):
    """独立核对记录中的提交、实际 HEAD、来源和下载退出码。"""
    state = checkout.get("status", "pending")
    if state != "passed":
        return state
    default_path = ROOT / "upstream" / row["week"] / row["project"]
    path = (ROOT / checkout.get("repo_path", default_path)).resolve()
    if not path.is_relative_to(ROOT / "upstream"):
        return "invalid"
    status = ROOT / checkout["run"] / "exit-code.txt"
    if not re.fullmatch(r"[a-f0-9]{40}", checkout.get("commit", "")):
        return "invalid"
    if not evidence_ok([str(status)]) or status.read_text().strip() != "0":
        return "invalid"

    def git(*args):
        """读取上游 checkout 的 Git 状态。"""
        return subprocess.run(["git", "-C", str(path), *args], capture_output=True,
                              text=True, timeout=5).stdout.strip()

    if git("rev-parse", "HEAD") != checkout["commit"]:
        return "invalid"
    return "passed" if git("remote", "get-url", "origin") == row["url"] else "invalid"


def runtime_proof(row, entries, commit):
    """从本项目运行目录核对每条退出记录和源码提交。"""
    parent = ROOT / "runs" / row["week"] / row["project"]
    directories = {
        parent / path.relative_to(parent).parts[0]
        for name in entries
        if (path := (ROOT / name).resolve()).is_relative_to(parent) and path != parent
    }
    proof = []
    for directory in sorted(directories):
        stamp = directory / "commit.txt"
        if not stamp.is_file() or stamp.read_text().strip() != commit:
            return []
        proof.append(str((directory / "exit-code.txt").relative_to(ROOT)))
    return proof if evidence_ok(proof) else []


def collect(row):
    """合并源码下载和后续人工验收，核对每个成功状态的证据。"""
    project = ROOT / "projects" / row["week"] / row["project"]
    checkout = read_json(project / "checkout.json")
    status = read_json(project / "status.json")
    states = {"checkout": validate_checkout(row, checkout)}
    evidence = {"checkout": ["checkout.json"], **status.get("evidence", {})}
    for field in list(FIELDS)[1:]:
        value = status.get(field, "pending")
        entries = evidence.setdefault(field, [])
        if value in ("passed", "not_applicable"):
            if not evidence_ok(entries) or status.get("commit") != checkout.get("commit") or states["checkout"] != "passed":
                value = "invalid"
        if value == "passed" and field in RUNTIME_FIELDS:
            proof = runtime_proof(row, entries, checkout["commit"])
            if proof:
                evidence[field] = list(dict.fromkeys([*entries, *proof]))
            else:
                value = "invalid"
        if value == "not_applicable" and field != "upstream_tests":
            value = "invalid"
        states[field] = value if value in LABELS else "invalid"
    mode = status.get("official_mode")
    if states["official"] == "passed" and mode not in MODES:
        states["official"] = "invalid"
    return dict(row, commit=checkout.get("commit", ""), states=states,
                blockers=status.get("blockers", []) + checkout.get("errors", []),
                project_dir=project, summary=status.get("summary", ""),
                evidence=evidence, mode=MODES.get(mode))


def evidence_links(directory, paths):
    """将已存在的项目证据转为可点击的 Markdown 入口。"""
    result = []
    for name in paths:
        path = directory / name if name == "checkout.json" else ROOT / name
        if path.is_file() and path.resolve().is_relative_to(ROOT):
            target = name if name == "checkout.json" else f"../../../{path.relative_to(ROOT)}"
            result.append(f"[{path.name}]({target})")
    return " · ".join(result) or "—"


def write_project(row):
    """为每个项目生成完整的分阶段 Markdown 验收入口。"""
    directory = row["project_dir"]
    heading = f'# {row["week"]} {row["project"]} 逐仓验收'
    upstream = row["url"].removesuffix(".git")
    lines = [heading, "", f'提交 `{row["commit"] or "待核对"}`。 [上游仓库]({upstream})', "",
             "| 阶段 | 状态 | 证据 |", "| --- | --- | --- |"]
    if row["mode"]:
        lines[4:4] = [f'案例环境为 {row["mode"]}。', ""]
    for field, title in FIELDS.items():
        links = evidence_links(directory, row["evidence"][field])
        lines.append(f'| {title} | {LABELS[row["states"][field]]} | {links} |')
    entries = {"source-index.md": "源码索引", "source.md": "调用链说明",
               "reproduction.md": "复跑步骤与实测结果", "lock.json": "环境和输入锁"}
    links = [f"[{label}]({path})" for path, label in entries.items() if (directory / path).is_file()]
    lines.extend(["", " · ".join(links), "", notes([row]), ""])
    (directory / "status.md").write_text("\n".join(lines), encoding="utf-8")


def table(rows):
    """生成以项目状态和本地文档为入口的 Markdown 明细表。"""
    output = ["| 周次 | 项目 | 提交 | " + " | ".join(FIELDS.values()) + " |",
              "| --- | --- | --- | " + " | ".join(["---"] * len(FIELDS)) + " |"]
    for row in rows:
        project = row["project_dir"]
        endpoint = (project / "status.md").relative_to(ROOT)
        link = f"[{row['project']}](../{endpoint})"
        states = " | ".join(LABELS[state] for state in row["states"].values())
        output.append(f"| {row['week']} | {link} | {row['commit'][:12] or '—'} | {states} |")
    return "\n".join(output)


def notes(rows):
    """提取经过项目记录的指标及实际阻塞。"""
    parts = []
    for row in rows:
        if row["summary"]:
            parts.append(f"- {row['project']} {row['summary']}")
        for item in row["blockers"]:
            if not isinstance(item, str):
                item = json.dumps(item, ensure_ascii=False)
            parts.append(f"- {row['project']} {item.replace(chr(10), ' ')}")
    return "\n".join(parts)


def write_tsv(rows):
    """导出全部项目的固定顺序及可机读状态。"""
    with (REPORTS / "status.tsv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow(["week", "project", "url", "commit", *FIELDS])
        for row in rows:
            writer.writerow([row["week"], row["project"], row["url"], row["commit"],
                             *row["states"].values()])


def complete(row):
    """只有代码、环境、分析、案例及测试证据齐全时才记完整通过。"""
    required = row["states"]
    return all(required[f] == "passed" for f in FIELDS if f != "upstream_tests") and (
        required["upstream_tests"] in {"passed", "not_applicable"}
    )


def main():
    """更新总进度与正式仓库所在周的报告。"""
    with (ROOT / "state/queue.tsv").open(encoding="utf-8") as stream:
        rows = [collect(row) for row in csv.DictReader(stream, delimiter="\t")]
    assert len(rows) == len({row["project"] for row in rows}) == 95
    for row in rows:
        write_project(row)
    timestamp = datetime.now().astimezone().isoformat(timespec="seconds")
    counts = {field: Counter(row["states"][field] for row in rows) for field in FIELDS}
    done = sum(complete(row) for row in rows)
    summary = [f"# 48 周课程执行进度", "", f"更新于 {timestamp}。完整通过 {done}/95。", "",
               "| 阶段 | 通过 | 受阻 | 失败 | 待执行 | 无独立测试 | 证据有误 |",
               "| --- | ---: | ---: | ---: | ---: | ---: | ---: |"]
    order = ("passed", "blocked", "failed", "pending", "not_applicable", "invalid")
    for field, title in FIELDS.items():
        values = " | ".join(str(counts[field][state]) for state in order)
        summary.append(f"| {title} | {values} |")
    summary.extend(["", "[工作站预检](preflight.md) · [课程队列](../state/queue.tsv) · [状态表](status.tsv)",
                    "", table(rows), "", "## 实测结果与待满足条件", "", notes(rows), ""])
    (REPORTS / "status.md").write_text("\n".join(summary), encoding="utf-8")
    for n in range(5, 47):
        week = f"W{n:02d}"
        group = [row for row in rows if row["week"] == week]
        content = [f"# {week} 学习与复现", "", f"更新于 {timestamp}。", "",
                   table(group), "", notes(group), ""]
        path = REPORTS / f"{week}.md"
        next_text = "\n".join(content)
        old_lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
        new_lines = next_text.splitlines()
        if old_lines[:2] != new_lines[:2] or old_lines[3:] != new_lines[3:]:
            path.write_text(next_text, encoding="utf-8")
    write_tsv(rows)
    for field in FIELDS:
        print(field, dict(counts[field]))
    print(f"完整通过 {done}/95")
    return int(any(counts[field]["invalid"] for field in FIELDS))


if __name__ == "__main__":
    sys.exit(main())
