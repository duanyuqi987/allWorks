#!/usr/bin/python3
"""从课程所指的实际 Git 树生成可跳转的源码研读目录。"""

import csv
import json
from pathlib import Path
import re
import subprocess
from urllib.parse import quote


ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "inputs/EmbodiedAI_95_Labs_48Weeks"
BUILDS = {"pyproject.toml", "setup.py", "requirements.txt", "package.json", "Cargo.toml",
          "go.mod", "CMakeLists.txt", "Makefile", "Dockerfile", "composer.json", "package.xml"}
SOURCES = {".c", ".cc", ".cpp", ".h", ".hpp", ".go", ".py", ".rs", ".js", ".jsx",
           ".ts", ".tsx", ".php", ".ipynb", ".sh", ".cu", ".cuh", ".xml", ".urdf"}


def tracked_files(repo, revision):
    """获取固定提交下的路径，避免把生成物当作上游源码。"""
    return subprocess.check_output(
        ["git", "-C", str(repo), "ls-tree", "-r", "--name-only", "-z", revision],
        text=True, timeout=30,
    ).split("\0")[:-1]


def under(path, *names):
    """识别位于目标目录下或有同名文件干的源码路径。"""
    item = Path(path)
    return item.suffix in SOURCES and any(name in item.parts or item.stem == name for name in names)


def candidates(files, hint):
    """依课程定位提示匹配实存路径，并补充构建与测试入口。"""
    anchors = re.findall(r"\x60([A-Za-z0-9_./-]+)\x60", hint)
    result = {name: [] for name in ("课程提及路径", "依赖与许可证", "官方示例线索", "测试与持续集成线索")}
    for path in sorted(files, key=lambda x: (x.count("/"), x.lower())):
        base = Path(path).name
        if any(path == anchor or path.startswith(anchor.rstrip("/") + "/") for anchor in anchors):
            result["课程提及路径"].append(path)
        if "/" not in path and (base in BUILDS or base.startswith(("README", "LICENSE", "COPYING"))):
            result["依赖与许可证"].append(path)
        if under(path, "demo", "demos", "example", "examples", "tutorial", "tutorials", "notebooks"):
            result["官方示例线索"].append(path)
        if path.startswith(".github/workflows/") or under(path, "test", "tests", "testing"):
            result["测试与持续集成线索"].append(path)
    return result


def write_index(row, checkout):
    """写入对应项目版本、课程阅读线索和上游永久链接。"""
    folder = ROOT / "projects" / row["week"] / row["project"]
    default_repo = ROOT / "upstream" / row["week"] / row["project"]
    repo = (ROOT / checkout.get("repo_path", default_repo)).resolve()
    if not repo.is_relative_to(ROOT / "upstream"):
        raise ValueError(f"checkout path is outside the upstream directory: {repo}")
    revision = checkout["commit"]
    link = row["url"].removesuffix(".git")
    hint_path = PACKAGE / row["course_path"] / "SOURCE_MAP.md"
    hint = hint_path.read_text(encoding="utf-8").split("## 实际阅读任务", 1)[0]
    source_paths = tracked_files(repo, revision)
    groups = candidates(source_paths, hint)
    text = [f"# {row['project']} 上游源码索引", "", f"课程周次 {row['week']}。"
            f"真实提交为 {revision}，Git 树有 {len(source_paths)} 条文件或子模块记录。",
            "", f"[固定提交]({link}/tree/{revision}) · "
            f"[课程阅读要求](../../../inputs/EmbodiedAI_95_Labs_48Weeks/{row['course_path']}/SOURCE_MAP.md)",
            "", "以下入口来自该提交的文件树。调用链、可运行用例与测试结果见各项目验收记录。", ""]
    for title, paths in groups.items():
        text.extend([f"## {title}", ""])
        if not paths:
            text.extend(["此索引未识别到匹配文件。", ""])
            continue
        limit = 12
        text.extend(f"- [{path}]({link}/blob/{revision}/{quote(path)})" for path in paths[:limit])
        text.extend([f"", f"本类识别 {len(paths)} 条。", ""])
    (folder / "source-index.md").write_text("\n".join(text), encoding="utf-8")


def main():
    """为已核对的 checkout 生成源码导航。"""
    count = 0
    with (ROOT / "state/queue.tsv").open(encoding="utf-8") as stream:
        for row in csv.DictReader(stream, delimiter="\t"):
            record = ROOT / "projects" / row["week"] / row["project"] / "checkout.json"
            if record.is_file():
                checkout = json.loads(record.read_text())
                if checkout["status"] == "passed":
                    write_index(row, checkout)
                    count += 1
    print(f"生成 {count} 份真实 Git 树索引")


if __name__ == "__main__":
    main()
