#!/usr/bin/python3
"""从身份核验和实际运行证据生成 W49–W64 进度。"""

from collections import Counter
from datetime import datetime
import json
from pathlib import Path
import subprocess
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
STAGES = {
    "checkout": "源码检出", "environment": "环境", "analysis": "源码分析",
    "offline": "离线实验", "official": "官方案例", "upstream_tests": "上游测试",
    "automation": "课程自动化",
}
STATUS = {
    "passed": "通过", "blocked": "受阻", "failed": "失败", "pending": "待执行",
    "not_applicable": "无独立测试", "invalid": "证据有误",
}
IDENTITY = {"new_verified": "确认新增", "existing": "复用原项目",
            "duplicate_new": "复用新增项目", "pending": "待核验"}
TOPICS = (
    "物理与控制环境", "数字孪生与 ROS 仿真", "动力学与操作任务", "持续学习基准",
    "步态训练与模仿", "运动规划与最优控制", "地面感知与状态估计", "关节与电机控制",
    "桌面四足套件", "经典四足控制", "四足仿真平台", "条件步态与强化学习",
    "ROS 智能体", "具身模型与动作候选", "CAD 与 EDA", "仿真和学习集成",
)


def read(path, default):
    """读取增量工作区内的清单。"""
    file = ROOT / path
    return json.loads(file.read_text()) if file.exists() else default


def write(path, lines):
    """保存当前进度，可直接被其他 Markdown 链接。"""
    file = ROOT / path
    file.parent.mkdir(parents=True, exist_ok=True)
    file.write_text("\n".join(lines).rstrip() + "\n")


def link(name, path):
    """保留 Markdown 相对路径。"""
    return f"[{name}]({quote(str(path), safe='/.-_#')})"


def checkout_state(item, source):
    """检查 Git 真实存在且内容锁与公开身份记录一致。"""
    if source.get("state") != "downloaded":
        return source.get("state", "pending")
    path = (ROOT / source["path"]).resolve()
    if not path.is_relative_to(ROOT / "repos") or source.get("repo_id") != item["repo_id"]:
        return "invalid"
    try:
        actual = subprocess.check_output(
            ["git", "-C", str(path), "rev-parse", "HEAD"], stderr=subprocess.DEVNULL,
            text=True, timeout=8,
        ).strip()
    except (subprocess.SubprocessError, OSError):
        return "invalid"
    return "passed" if actual == source.get("sha") else "invalid"


def report_evidence(entries, sha, phase):
    """确认阶段引用本机运行，退出码为零且源提交相符。"""
    for entry in entries:
        path = (ROOT / entry).resolve()
        if not path.is_relative_to(ROOT / "runs") or not path.is_file() or path.name != "exit-code.txt":
            continue
        stamp = path.parent / "commit.txt"
        if phase == "offline" or (stamp.is_file() and stamp.read_text().strip() == sha):
            if path.read_text().strip() == "0" and (path.parent / "argv.sh").is_file():
                return True
    return False


def project_status(item, download):
    """用当前项目记录与运行日志更新独立验收入口。"""
    pid = item["project_id"]
    folder = Path("analysis") / pid
    info = read(folder / "status.json", {})
    sha = download.get("sha", "")
    stages = {"checkout": checkout_state(item, download)}
    mode = {"full": "完整浅检出", "sparse": "稀疏检出"}.get(download.get("checkout_mode"), "待检出")
    count = (f"本地 {download['checked_out_files']} 个文件，固定 Git 树 {download['tracked_files']} 个路径。"
             if stages["checkout"] == "passed" else "")
    lines = [f"# {pid} {item['canonical']} 验收", "",
             f"{item['week']}，原记录 {item['record_id']}，仓库数字 ID {item['repo_id']}。",
             f"固定 Git 提交 {sha or '待检出'}。{mode}。{count}", "",
             "| 阶段 | 状态 | 证据 |", "| --- | --- | --- |",
             f"| 源码检出 | {STATUS[stages['checkout']]} | [上游身份]({item['metadata_url']}) |"]
    for field, name in list(STAGES.items())[1:]:
        value, entries = info.get(field, "pending"), info.get("evidence", {}).get(field, [])
        if value == "passed" and field != "analysis" and not report_evidence(entries, sha, field):
            value = "invalid"
        if value == "passed" and field == "analysis" and not (ROOT / folder / "SOURCE_MAP.md").is_file():
            value = "invalid"
        stages[field] = value
        evidence = " · ".join(link(Path(p).name, Path("../..") / p) for p in entries if (ROOT / p).is_file())
        lines.append(f"| {name} | {STATUS[value]} | {evidence or '—'} |")
    audit = read(folder / "source-audit.json", {})
    audit_state = "pending"
    if sha and audit.get("commit") == sha:
        if audit.get("python_errors"):
            audit_state = "failed"
        else:
            audit_state = "passed" if report_evidence([audit["evidence"]], sha, "source_audit") else "invalid"
        lines.append(f"| 静态源码检查 | {STATUS[audit_state]} | [上游入口与解析结果](SOURCE_INDEX.md) |")
    pages = ("README.md", "SOURCE_MAP.md", "ENV.md", "EXPERIMENT.md", "LICENSE_REVIEW.md", "source_scope.txt")
    lines.extend(["", " · ".join(link(p, p) for p in pages if (ROOT / folder / p).is_file()), "",
                  info.get("summary", ""), download.get("reason", "")])
    lines.extend(f"- {part}" for part in info.get("blockers", []))
    write(folder / "status.md", lines)
    return dict(item, stages=stages, source_audit=audit_state, checkout_mode=download.get("checkout_mode"),
                reason=info.get("summary") or download.get("reason", ""))


def project_link(item, prefix):
    """保留旧项目复用和新仓库的唯一入口。"""
    project = item.get("project_id")
    if item["status"] == "existing":
        files = list(ROOT.parent.glob(f"projects/W*/{project}/status.md"))
        if files:
            return link(project, prefix / ".." / files[0].relative_to(ROOT.parent))
    return link(project, prefix / "analysis" / project / "status.md") if project else "待核验"


def entries(records, prefix):
    """按原始顺序写课程目标与仓库交叉索引。"""
    output = ["| 原编号 | 公开仓库 | 项目入口 | 身份结果 | 验收任务 |",
              "| --- | --- | --- | --- | --- |"]
    for r in records:
        name = r.get("canonical") or r.get("observed_target")
        upstream = f"[{name}](https://github.com/{name})" if name else "待核验"
        output.append(f"| {r['record_id']} | {upstream} | {project_link(r, prefix)} | "
                      f"{IDENTITY[r['status']]} | {r['learning_task'].replace('|', '/')} |")
    return output


def weekly(records):
    """生成 16 个新增学习周及 64 周总导航。"""
    roadmap = ["# 64 周学习路线", "", "[原 W01–W48](../../readme_20261229.md)", ""]
    for no, topic in enumerate(TOPICS, 49):
        week = f"W{no}"
        group = [r for r in records if r["week"] == week]
        assert len(group) == 4
        write(f"weeks/{week}/README.md", [f"# {week} {topic}", "", *entries(group, Path("../.."))])
        roadmap.append(f"- {link(f'{week} {topic}', Path('../weeks') / week / 'README.md')}")
    write("docs/64周学习路线.md", roadmap)
    for output, title in (
        ("docs/具身智能增量学习手册.md", "增量学习手册"), ("inventory/cross_reference.md", "64 条原记录交叉索引"),
    ):
        write(output, [f"# {title}", "", *entries(records, Path(".."))])


def overall(manifest, projects):
    """按身份、下载和实跑阶段输出当前成果。"""
    totals = {key: dict(Counter(row["stages"][key] for row in projects)) for key in STAGES}
    summary = manifest["summary"]
    modes = Counter(row["checkout_mode"] for row in projects if row["stages"]["checkout"] == "passed")
    complete = sum(all(row["stages"][key] == "passed" for key in STAGES if key != "upstream_tests")
                   and row["stages"]["upstream_tests"] in ("passed", "not_applicable") for row in projects)
    audits = Counter(row["source_audit"] for row in projects)
    snapshot = {"incoming_records": 64, "original_existing": 95, "identity": summary, "stages": totals,
                "checkout_mode": dict(modes), "all_stages_passed": complete, "source_audit": dict(audits),
                "baseline_alias_unchecked": manifest["baseline_alias_pending"]}
    if not summary.get("pending") and not manifest["baseline_alias_pending"]:
        snapshot["final_unique_total"] = 95 + len(projects)
    (ROOT / "reports/test_results.json").write_text(json.dumps(snapshot, ensure_ascii=False, indent=2) + "\n")
    lines = ["# 增量项目验收", "", datetime.now().astimezone().isoformat(timespec="seconds"), "",
             f"64 条原始记录，{len(projects)} 个新增，{summary.get('existing', 0)} 条复用原项目，"
             f"{summary.get('duplicate_new', 0)} 条组内复用，{summary.get('pending', 0)} 条待核验。", "",
             f"完整浅检出 {modes['full']} 个，稀疏检出 {modes['sparse']} 个，"
             f"满足当前项目全部阶段的有 {complete} 个。", "",
             f"静态源码检查通过 {audits['passed']} 个，解析失败 {audits['failed']} 个。", "",
             "| 阶段 | " + " | ".join(STATUS.values()) + " |",
             "| --- | ---: | ---: | ---: | ---: | ---: | ---: |"]
    for key, stage in totals.items():
        counts = " | ".join(str(stage.get(value, 0)) for value in STATUS)
        lines.append(f"| {STAGES[key]} | {counts} |")
    lines.extend(["", "[64 周路线](../docs/64周学习路线.md) · [原始记录对照](../inventory/cross_reference.md)", "",
                  "| 项目 | 仓库 | 检出 | 官方案例 | 上游测试 | 实测或阻塞 |", "| --- | --- | --- | --- | --- | --- |"])
    for row in projects:
        key = project_link(row, Path(".."))
        s = row["stages"]
        reason = row["reason"].replace("\n", " ").replace("|", "/")
        mode = {"full": "完整浅检出", "sparse": "稀疏检出"}.get(row["checkout_mode"], STATUS[s["checkout"]])
        lines.append(f"| {key} | {row['canonical']} | {mode} | "
                     f"{STATUS[s['official']]} | {STATUS[s['upstream_tests']]} | {reason or '待执行'} |")
    write("reports/FINAL.md", lines)
    print(f"新增 {len(projects)} 个工作项，已通过源码检出 {totals['checkout'].get('passed', 0)} 个")


def main():
    """更新当前课程和各新增项目的证据索引。"""
    manifest = read("inventory/resolved_manifest.json", {})
    assert len(manifest["records"]) == sum(manifest["summary"].values()) == 64
    downloads = read("inventory/download_log.json", {})
    projects = [project_status(row, downloads.get(row["project_id"], {}))
                for row in manifest["records"] if row["status"] == "new_verified"]
    weekly(manifest["records"])
    overall(manifest, projects)


if __name__ == "__main__":
    main()
