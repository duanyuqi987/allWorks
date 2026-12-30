#!/usr/bin/python3
"""依据当日证据追加 HTML 测试表并更新复跑 Markdown。"""

from collections import Counter
import csv
from datetime import datetime
from html import escape
import json
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[1]
PHASES = {
    "environment": "环境",
    "official": "官方案例",
    "upstream_tests": "上游测试",
    "automation": "课程断言",
}
TRANSLATION = {
    "passed": "通过", "failed": "失败", "blocked": "受阻",
    "pending": "待执行", "not_applicable": "无独立测试",
}
INSERT = "<!-- 下一条记录 -->"
EXPANSION = ROOT / "EmbodiedAI_OSS_Expansion_64"


def detected_runs(record, stage, date, directory_root=ROOT):
    """选取状态证据指向的本日独立运行。"""
    for entry in record.get("evidence", {}).get(stage, []):
        if not entry.startswith("runs/"):
            continue
        directory = Path(entry).parent
        marker = directory_root / directory / "start.tsv"
        if marker.is_file():
            stamp = marker.read_text().strip().split("\t")[-1]
            if stamp.startswith(date):
                yield directory, stamp


def link(path, label):
    """生成相对当前 HTML 的本地证据链接。"""
    return f'<a href="../{escape(str(path), quote=True)}">{escape(label)}</a>'


def tested_rows(date):
    """为当天各阶段收集命令、模型与退出证据。"""
    for file in sorted((ROOT / "projects").glob("*/*/status.json")):
        record = json.loads(file.read_text())
        if not record.get("project") or not record.get("week"):
            continue
        for stage, label in PHASES.items():
            for directory, stamp in dict(detected_runs(record, stage, date)).items():
                proof = ROOT / directory / "exit-code.txt"
                code = proof.read_text().strip() if proof.is_file() else "—"
                yield [escape(stamp), escape(f"{record['week']} {record['project']} {label}"),
                       link(directory / "argv.sh", "执行命令"),
                       escape(record.get("commit", "—")[:12] + " " + (record.get("official_mode") or "")),
                       escape(TRANSLATION.get(record.get(stage), "待核验") + f" · 退出 {code}"),
                       escape(record.get("summary") or "详见当前项目 Markdown"),
                       link(directory, "原始日志") + " · " + link(file.relative_to(ROOT).with_name("status.md"), "项目验收")]


def expansion_rows(date):
    """收集增量案例、上游测试和静态核对的当日运行。"""
    prefix = EXPANSION.relative_to(ROOT)
    downloads = json.loads((EXPANSION / "inventory/download_log.json").read_text())
    for project, source in sorted(downloads.items()):
        group = EXPANSION / "analysis" / project
        phases = dict(PHASES, offline="离线实验", source_audit="源码静态检查")
        path, audit_path = group / "status.json", group / "source-audit.json"
        record = json.loads(path.read_text()) if path.exists() else {}
        if audit_path.exists():
            audit = json.loads(audit_path.read_text())
            record.setdefault("evidence", {})["source_audit"] = [audit["evidence"]]
        for phase, label in phases.items():
            for directory, stamp in dict(detected_runs(record, phase, date, EXPANSION)).items():
                log = prefix / directory
                code = ROOT / log / "exit-code.txt"
                status = code.read_text().strip() if code.exists() else "—"
                summary = record.get("summary", "固定源码静态检查，路径与错误记录见项目页。")
                yield [escape(stamp), escape(f"{source['week']} {project} {label}"),
                       link(log / "argv.sh", "执行命令"), escape(source.get("sha", "—")[:12]),
                       escape(f"退出 {status}"), escape(summary),
                       link(log, "原始日志") + " · " + link(group.relative_to(ROOT) / "status.md", "项目验收")]


def expansion_statistics():
    """返回增量证据索引中的计数。"""
    path = EXPANSION / "reports/test_results.json"
    if not path.is_file():
        return 0, 0
    result = json.loads(path.read_text())
    return result["stages"]["checkout"].get("passed", 0), result.get("all_stages_passed", 0)


def stats():
    """读取经过证据检查生成的总进度。"""
    with (ROOT / "reports/status.tsv").open() as file:
        rows = list(csv.DictReader(file, delimiter="\t"))
    totals = Counter(row["official"] for row in rows)
    complete = sum(all(row[key] == "passed" for key in ("checkout", "environment", "analysis", "official", "automation"))
                   and row["upstream_tests"] in ("passed", "not_applicable") for row in rows)
    return len(rows), complete, totals["blocked"]


def record_html(path, now, metrics, reason):
    """追加以时间、文件、原因和现场指标为主的迭代表。"""
    total, complete, blocked = metrics
    fetched, expanded = expansion_statistics()
    heading = f"{now.date()} 逐仓验收与测试"
    brief = (f"源码已核验 {total} 项，完整通过 {complete} 项。"
             f"已有 {blocked} 项官方案例记录具体阻塞。"
             f"增量项目已检出 {fetched} 个，{expanded} 个已满足当前实验的全部阶段。")
    titles = ["测试时间", "对象和场景", "命令", "版本和运行环境", "状态", "指标和判断", "日志和后续"]
    date = str(now.date())
    previous = path.read_text() if path.exists() else ""
    receipts = [row for row in (*tested_rows(date), *expansion_rows(date)) if row[2] not in previous]
    rows = "\n".join("<tr>" + "".join(f"<td>{value}</td>" for value in row) + "</tr>" for row in receipts)
    table = "<table><thead><tr>" + "".join(f"<th>{name}</th>" for name in titles) + "</tr></thead>"
    table += "<tbody>" + rows + "</tbody></table>"
    section = f"<section><h2>{now.isoformat(timespec='seconds')}</h2>"
    section += f"<p>{escape(brief)} {escape(reason)}</p>"
    section += f"<p>{link('reports/status.md', '逐仓汇总')} · {link('docs/allworks-2026-12-issue-log.md', '问题台账')}</p>"
    section += table + "</section>\n"
    document = (previous if previous else
                f'<!doctype html><html lang="zh-CN"><meta charset="utf-8"><title>{heading}</title>'
                '<style>body{font:16px/1.6 sans-serif;margin:3rem auto;max-width:108rem;padding:0 1rem;color:#172335}'
                'table{border-collapse:collapse;font-size:.91rem;width:100%}td,th{padding:.45rem;border:1px solid #cbd5e1;'
                'text-align:left;vertical-align:top}th{background:#eef3f8}section{margin-bottom:3rem}</style>'
                f'<body><h1>{heading}</h1>\n{INSERT}\n</body></html>\n')
    if INSERT not in document:
        raise ValueError(f"missing append marker: {path}")
    path.write_text(document.replace(INSERT, section + INSERT, 1))


def record_markdown(path, now, metrics):
    """更新课程操作者日常入口，保留日志与周报索引。"""
    total, complete, blocked = metrics
    fetched, expanded = expansion_statistics()
    text = f"""# {now.date()} 具身智能课程续跑

截至 {now.isoformat(timespec='seconds')}，{total} 个真实上游源码已核验，{complete} 个项目完整通过。已记录 {blocked} 个官方案例的具体阻塞。

64 条增量记录核验后得到 55 个独立新仓库，已检出 {fetched} 个。{expanded} 个已满足当前实验的全部阶段。

[95 个项目验收页](reports/status.md) · [48 周入口](readme_20261229.md#48-周报告) · [当日测试表](docs/allworks-{now.date()}.html) · [驱动排查](reports/nvidia-driver-20261230.md)

[64 周路线](EmbodiedAI_OSS_Expansion_64/docs/64周学习路线.md) · [55 个增量项目验收](EmbodiedAI_OSS_Expansion_64/reports/FINAL.md)

## 复跑命令

~~~bash
cd /media/ps/lanyuebot/ThirdWorks/allWorks
bash tools/init-queue.sh
/usr/bin/python3 tools/report-status.py
bash projects/W29/P049/verify.sh
bash projects/W31/P054/verify.sh
bash projects/W33/P059/verify.sh
bash projects/W35/P061/verify.sh
bash projects/W35/P062/verify.sh
bash projects/W35/P075/verify.sh
bash projects/W39/P073/verify.sh
/usr/bin/python3 EmbodiedAI_OSS_Expansion_64/scripts/report.py
~~~

每次命令写入独立的 `runs/Wxx/Pxxx/`。项目的 `status.md` 可直达环境、源码分析、案例命令与原始结果。前台复跑可用 Ctrl+C 停止。模型和资料的版本与许可见各项目的锁文件和复现文档。

## 今日使用要点

驱动与 CUDA 实测和五项 GPU 案例进度见对应入口。CPU 及软件渲染案例按项目锁定的环境复跑。 [驱动实测](reports/nvidia-driver-20261230.md) · [五项 GPU 案例](reports/gpu-prerequisites.md)
"""
    path.write_text(text)


def main():
    """生成当前日期的报告及操作入口。"""
    now = datetime.now().astimezone()
    metrics = stats()
    notes = " ".join(sys.argv[1:]) or "依据锁定源码和真实运行日志更新验收。"
    record_html(ROOT / "docs" / f"allworks-{now.date()}.html", now, metrics, notes)
    record_markdown(ROOT / f"readme_{now:%Y%m%d}.md", now, metrics)


if __name__ == "__main__":
    main()
