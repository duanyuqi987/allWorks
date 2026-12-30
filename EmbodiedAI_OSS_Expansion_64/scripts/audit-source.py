#!/usr/bin/python3
"""从固定 Git 检出生成入口索引，并检查选定 Python 文件能否被解析。"""

import argparse
import ast
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
import json
import os
from pathlib import Path
import subprocess
import sys
from urllib.parse import quote


ROOT = Path(__file__).resolve().parents[1]
ENTRY_FILES = {
    "CMakeLists.txt", "pyproject.toml", "setup.py", "package.xml", "package.json",
    "requirements.txt", "environment.yml", "Cargo.toml", "platformio.ini", "Makefile",
}
RUN_DIRS = {"demo", "demos", "example", "examples", "sample", "samples", "tutorial", "tutorials"}
TEST_DIRS = {"test", "tests", "unittest", "unittests", "testing"}


def tracked(repo):
    """从实际 Git 索引取得已物化的路径，保持上游固定版本。"""
    output = subprocess.check_output(["git", "-C", repo, "ls-files", "-t", "-z"], text=True)
    return [Path(line[2:]) for line in output.split("\0")
            if line.startswith("H ") and (repo / line[2:]).is_file() and not (repo / line[2:]).is_symlink()]


def candidates(files, directories):
    """选择能对应到上游样例或测试的文件名。"""
    return [p for p in files if p.suffix in (".py", ".c", ".cc", ".cpp", ".sdf", ".wbt", ".launch")
            and (directories.intersection(p.parts[:-1]) or
                 (directories == TEST_DIRS and p.name.startswith("test_")))]


def python_symbols(repo, files):
    """只解析源码获得类和函数名，保留解析失败位置。"""
    counts, errors, symbols = Counter(), [], []
    for path in files:
        if path.suffix != ".py":
            continue
        try:
            tree = ast.parse((repo / path).read_bytes(), filename=str(path))
            counts["parsed"] += 1
        except (SyntaxError, ValueError, OSError) as exc:
            errors.append(f"{path}:{getattr(exc, 'lineno', None) or 0} {getattr(exc, 'msg', str(exc))}")
            continue
        names = [node.name for node in tree.body
                 if isinstance(node, (ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef))]
        if names:
            symbols.append((path, names[:6]))
    return counts["parsed"], errors, symbols


def upstream_link(repo, commit, path):
    """链接到已锁定的源文件，包括嵌套相对路径。"""
    return f"[{path}](https://github.com/{repo}/blob/{commit}/{quote(str(path))})"


def overview(item, files, parsed, errors, symbols):
    """生成用于定位输入、实现与官方测试入口的 Markdown。"""
    name, commit = item["canonical"], item["sha"]
    prefix = f"{item['project']} {name}"
    lines = [f"# {prefix} 上游源码入口", "",
             f"固定提交 `{commit}`，本次读取了 {len(files)} 个实际检出文件。",
             f"Python 解析通过 {parsed} 个，失败 {len(errors)} 个。使用 Python {sys.version.split()[0]}。",
             "本节是静态检查。执行官方案例、构建扩展和运行上游测试均以对应阶段的实测为准。", ""]
    links = [("构建与环境清单", [p for p in files if p.name in ENTRY_FILES][:14]),
             ("上游样例候选", candidates(files, RUN_DIRS)[:12]),
             ("上游测试候选", candidates(files, TEST_DIRS)[:12])]
    for title, paths in links:
        lines += [f"## {title}", ""]
        lines += [f"- {upstream_link(name, commit, p)}" for p in paths] or ["当前检出范围内未发现。"]
        lines.append("")
    choices = [(p, names) for p, names in symbols if not (RUN_DIRS | TEST_DIRS).intersection(p.parts[:-1])]
    if choices:
        lines += ["## 主要 Python 文件与入口符号", ""]
        for p, names in sorted(choices, key=lambda x: (len(x[0].parts), str(x[0])))[:12]:
            lines.append(f"- {upstream_link(name, commit, p)} · " + "、".join(f"`{x}`" for x in names))
    if errors:
        lines += ["", "## 解析失败", ""] + [f"- `{entry}`" for entry in errors]
    return "\n".join(lines).rstrip() + "\n"


def audit(project, item):
    """保存对当前实际源码的检查及与 runner 对应的证据。"""
    repo, run = Path(os.environ["EW_REPO"]), Path(os.environ["EW_RUN_DIR"])
    if (run / "commit.txt").read_text().strip() != item["sha"] or repo != ROOT / item["path"]:
        raise ValueError("源工作树与下载记录不符")
    files = tracked(repo)
    if not files:
        raise ValueError("没有可复核的工作树文件")
    parsed, errors, symbols = python_symbols(repo, files)
    result = {"project": project, "commit": item["sha"], "inspected": len(files),
              "python_parsed": parsed, "python_errors": errors,
              "evidence": str((run / "exit-code.txt").relative_to(ROOT))}
    output = ROOT / "analysis" / project
    (output / "SOURCE_INDEX.md").write_text(overview(item, files, parsed, errors, symbols))
    (output / "source-audit.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps(result, ensure_ascii=False))
    return int(bool(errors))


def run_one(project):
    """用课程工具为一个项目记录版本、文件范围和退出码。"""
    command = ["bash", str(ROOT / "scripts/run-check.sh"), project, "offline", "100", "--",
               sys.executable, str(Path(__file__).resolve()), "--project", project]
    result = subprocess.run(command, capture_output=True, text=True)
    print(project, (result.stdout or result.stderr).strip(), flush=True)
    return result.returncode


def main():
    """运行单项，或对已检出的公开仓库做一轮独立源码检查。"""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project")
    args = parser.parse_args()
    items = json.loads((ROOT / "inventory/download_log.json").read_text())
    if args.project:
        return audit(args.project, items[args.project])
    projects = [k for k, item in items.items() if item["state"] == "downloaded"]
    with ThreadPoolExecutor(max_workers=6) as pool:
        codes = list(pool.map(run_one, projects))
    print(f"完成 {len(codes)} 个静态源码检查，其中 {sum(code == 0 for code in codes)} 个退出 0")
    return int(any(codes))


if __name__ == "__main__":
    raise SystemExit(main())
