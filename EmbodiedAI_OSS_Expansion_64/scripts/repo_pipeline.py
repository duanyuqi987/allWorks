#!/usr/bin/python3
"""核验增量项目的公开身份，固定源码并保留运行证据。"""

import argparse
from collections import Counter
from concurrent.futures import as_completed, ThreadPoolExecutor
import csv
from datetime import datetime
import fcntl
from html import unescape
import json
from pathlib import Path
import re
import subprocess
import tempfile
from urllib.parse import urlsplit

from source_checkout import expand_sources, fetch_checkout, git, resolve as resolve_source


ROOT = Path(__file__).resolve().parents[1]
INV = ROOT / "inventory"
NAME = re.compile(r"[A-Za-z0-9_-][A-Za-z0-9_.-]*/[A-Za-z0-9_-][A-Za-z0-9_.-]*")
SHA = re.compile(r"[0-9a-f]{40}")
LARGE_KIB = 512 * 1024


def now():
    """记录工作站的本地时间。"""
    return datetime.now().astimezone().isoformat(timespec="seconds")


def read_json(name, default):
    """加载已保存在清单中的数据。"""
    path = INV / name
    return json.loads(path.read_text()) if path.is_file() else default


def write_json(name, data):
    """原子更新增量清单，便于读者随时使用。"""
    path = INV / name
    with tempfile.NamedTemporaryFile("w", encoding="utf-8", dir=INV, delete=False) as handle:
        json.dump(data, handle, ensure_ascii=False, indent=2)
        handle.write("\n")
        staged = Path(handle.name)
    staged.replace(path)


def read_tsv(name):
    """使用手册附录实际的列名与分隔符。"""
    with (INV / name).open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def write_table(name, rows, fields, delimiter="\t"):
    """以固定列顺序更新人可读或机器可读清单。"""
    with (INV / name).open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, delimiter=delimiter, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def github_page(url, host):
    """读取 GitHub 公共 HTTPS 页面，无需装载账号凭据。"""
    result = subprocess.run(
        ["curl", "-fsSL", "--proto", "=https", "--proto-redir", "=https",
         "--max-redirs", "3", "--connect-timeout", "6", "--max-time", "18",
         "--max-filesize", "3000000", "--write-out", "\n%{url_effective}", url],
        text=True, capture_output=True, timeout=22,
    )
    if result.returncode != 0:
        raise RuntimeError(result.stderr.strip()[-260:])
    body, effective = result.stdout.rsplit("\n", 1)
    if urlsplit(effective).netloc.lower() != host:
        raise ValueError("GitHub returned an unexpected public URL")
    return body, effective


def github_api(name):
    """通过官方 API 获取可用的仓库数字身份与发行信息。"""
    raw, url = github_page(f"https://api.github.com/repos/{name}", "api.github.com")
    body = json.loads(raw)
    if body["private"] or body.get("disabled") or body.get("visibility", "public") != "public":
        raise ValueError("仓库 API 未证明可作为公开项目下载")
    return {
        "repo_id": int(body["id"]), "canonical": body["full_name"],
        "default_branch": body["default_branch"], "archived": bool(body["archived"]),
        "license": (body.get("license") or {}).get("spdx_id"),
        "size_kib": int(body["size"]), "metadata_url": url, "metadata_method": "GitHub API",
    }


def github_html(name):
    """从官方公开仓库页交叉核验 ID 和重命名后的地址。"""
    body, effective = github_page(f"https://github.com/{name}", "github.com")
    repo = re.search(r'name="octolytics-dimension-repository_nwo" content="([^"]+)"', body)
    ident = re.search(r'name="octolytics-dimension-repository_id" content="([0-9]+)"', body)
    public = re.search(r'name="octolytics-dimension-repository_public" content="(true|false)"', body)
    branch = re.search(r'"defaultBranch":"([^"]+)"', body)
    archived = re.search(r'"isArchived":(true|false)', body)
    if not (ident and repo and public and public[1] == "true"):
        raise ValueError("GitHub 页面未显示公开数字仓库身份")
    return {
        "repo_id": int(ident[1]), "canonical": unescape(repo[1]),
        "default_branch": unescape(branch[1]) if branch else None,
        "archived": archived[1] == "true" if archived else None, "license": None,
        "size_kib": None, "metadata_url": effective, "metadata_method": "GitHub 公开仓库页",
    }


def metadata(name, prefer_api):
    """按官方可得证据核验身份，保留无法获取的字段。"""
    if not NAME.fullmatch(name):
        raise ValueError("非法仓库名称")
    methods = (github_api, github_html) if prefer_api else (github_html, github_api)
    errors = []
    for method in methods:
        try:
            result = method(name)
            assert NAME.fullmatch(result["canonical"])
            result["checked_at"] = now()
            return result
        except (AssertionError, KeyError, ValueError, RuntimeError, subprocess.TimeoutExpired) as exc:
            errors.append(str(exc))
    return {"error": "；".join(errors)[:500], "checked_at": now()}


def refresh_metadata(names, cache_name, prefer_api):
    """并发补齐缺失的官方元数据，缓存已有成功结果。"""
    cache = read_json(cache_name, {})
    missing = sorted({name for name in names if not cache.get(name.lower(), {}).get("repo_id")})
    with ThreadPoolExecutor(max_workers=8) as pool:
        results = pool.map(lambda name: metadata(name, prefer_api), missing)
        for name, item in zip(missing, results):
            cache[name.lower()] = item
            write_json(cache_name, cache)
    return cache


def expected_names(row, redirect):
    """结合短链落点、明确原文及候选做一次身份判断。"""
    candidates = row["candidate_owner_repo"].split(";")
    if redirect:
        return redirect, "本机短链跳转", candidates
    if row["identity_status"] == "redirect":
        return candidates[0], "手册已有跳转记录", candidates
    if row["identity_status"] == "display":
        return candidates[0], "手册完整地址", candidates
    return None, None, candidates


def baseline_map(baseline, cache):
    """构建原有项目的名称和项目数字身份映射。"""
    names, ids, pending = {}, {}, []
    for row in baseline:
        name, project = row["owner_repo"], row["project_id"]
        names[name.lower()] = project
        item = cache.get(name.lower(), {})
        if item.get("repo_id"):
            names[item["canonical"].lower()] = project
            ids[item["repo_id"]] = project
        else:
            pending.append(project)
    return names, ids, pending


def resolved_record(row, short, cache):
    """给一条原始记录加入证据，未核实候选继续保留。"""
    chosen, method, candidates = expected_names(row, short.get("owner_repo"))
    result = dict(row, status="pending", project_id="", identity_method=method, week=week_of(row["record_id"]))
    if chosen is None:
        return dict(result, reason="本次未观察到可核验的 GitHub 短链落点")
    item = cache.get(chosen.lower(), {})
    if not item.get("repo_id"):
        return dict(result, reason=item.get("error", "缺少 GitHub 公开身份元数据"))
    known = {name.lower() for name in candidates}
    if chosen.lower() not in known and item["canonical"].lower() not in known:
        matching_ids = {cache.get(x, {}).get("repo_id") for x in known}
        review = read_json("reviewed_redirects.json", {}).get(row["record_id"], {})
        verified = review.get("canonical") == item["canonical"] and bool(review.get("evidence"))
        if item["repo_id"] not in matching_ids and not verified:
            return dict(result, observed_target=item["canonical"], reason="实际短链与手册地址不一致，待核实")
        if verified:
            result["identity_review"] = review["evidence"]
    return dict(result, **item, resolved_name=chosen, status="confirmed")


def week_of(record):
    """原始编号保持与手册 W49 至 W64 的分组一致。"""
    return f"W{49 + 4 * 'ABCD'.index(record[0]) + (int(record[1:]) - 1) // 4}"


def allocate(records, old_names, old_ids):
    """按数字身份分配永久 P 号，复用既有编号。"""
    allocations = read_json("allocations.json", {})
    primary = {}
    for record in records:
        if record["status"] != "confirmed":
            continue
        identity = record["repo_id"]
        prior = old_ids.get(identity) or old_names.get(record["canonical"].lower()) or old_names.get(record["resolved_name"].lower())
        if prior:
            record.update(status="existing", project_id=prior)
        elif identity in primary:
            record.update(status="duplicate_new", project_id=primary[identity])
        else:
            pid = allocations.setdefault(str(identity), f"P{96 + len(allocations):03}")
            record.update(status="new_verified", project_id=pid)
            primary[identity] = pid
    write_json("allocations.json", allocations)


def resolve(only_baseline=False):
    """核验 64 条记录与原有项目，输出交叉映射和工作清单。"""
    baseline = read_tsv("baseline95.tsv")
    incoming = read_tsv("incoming.tsv")
    assert len(baseline) == 95 and len(incoming) == 64
    if only_baseline:
        cache = refresh_metadata([row["owner_repo"] for row in baseline], "baseline_identities.json", False)
        print("原课程已获得数字仓库身份", sum(bool(item.get("repo_id")) for item in cache.values()))
        return
    shorts = read_json("short_link_evidence.json", {})
    names = []
    for row in incoming:
        name, _, candidates = expected_names(row, shorts.get(row["short_url"], {}).get("owner_repo"))
        if name:
            names.append(name)
            if name.lower() not in {item.lower() for item in candidates}:
                names.extend(candidates)
    cache = refresh_metadata(names, "github_cache.json", True)
    old = read_json("baseline_identities.json", {})
    old_names, old_ids, pending = baseline_map(baseline, {**old, **cache})
    records = [resolved_record(row, shorts.get(row["short_url"], {}), cache) for row in incoming]
    allocate(records, old_names, old_ids)
    result = {"records": records, "baseline_alias_pending": pending,
              "summary": dict(Counter(row["status"] for row in records)), "checked_at": now()}
    write_json("resolved_manifest.json", result)
    write_table("pending.tsv", [r for r in records if r["status"] == "pending"],
                ["record_id", "short_url", "candidate_owner_repo", "observed_target", "reason"])
    write_table("project_index.csv", [r for r in records if r["status"] == "new_verified"],
                ["project_id", "week", "record_id", "repo_id", "canonical", "default_branch",
                 "license", "archived", "size_kib", "metadata_url"], ",")
    print(result["summary"], "旧库身份待核", len(pending))


def checkout(entry, previous, allow_large, sources, force_sparse, includes):
    """验证或下载单个项目，返回实际工作树与证据。"""
    project, name = entry["project_id"], entry["canonical"]
    url = f"https://github.com/{name}.git"
    dest = ROOT / "repos" / project
    record = dict(project=project, repo_id=entry["repo_id"], canonical=name, url=url,
                  week=entry["week"], checked_at=now(), license=entry.get("license"),
                  archived=entry.get("archived"), size_kib=entry.get("size_kib"))
    try:
        if not NAME.fullmatch(name) or not re.fullmatch(r"P\d{3}", project):
            raise ValueError("无效的项目身份")
        if not dest.exists():
            size = entry.get("size_kib") or 0
            if size > LARGE_KIB and not allow_large and not force_sparse:
                raise ValueError("GitHub 体积提示超过 512 MiB，待确认")
            setup = sources.get(project, {})
            ref, revision = resolve_source(ROOT, url, setup.get("pin"))
            record.update(ref=ref, requested_sha=revision)
            partial = force_sparse or size == 0 or size > 12 * 1024
            try:
                fetch_checkout(dest, url, ref, revision, partial, setup.get("paths", []))
            except RuntimeError as exc:
                if partial:
                    raise
                record["initial_full_error"] = str(exc)[:600]
                fetch_checkout(dest, url, ref, revision, True, setup.get("paths", []))
        record.setdefault("ref", previous.get("ref", "HEAD"))
        if includes:
            if previous.get("checkout_mode") != "sparse" or git(dest, "remote", "get-url", "origin") != url:
                raise ValueError("源码补充要求已有锁定的稀疏检出")
            expand_sources(dest, previous["sha"], includes)
        return verify_checkout(dest, url, record, previous)
    except (RuntimeError, ValueError, OSError, subprocess.TimeoutExpired) as exc:
        return dict(record, state="blocked", reason=str(exc)[:700])


def verify_checkout(dest, url, record, previous):
    """核对实际源码、提交、原始远端与干净工作树。"""
    if dest.is_symlink() or not (dest / ".git").is_dir() or git(dest, "remote", "get-url", "origin") != url:
        raise ValueError("现有目录与预期原始仓库不相符")
    commit = git(dest, "rev-parse", "HEAD")
    if not SHA.fullmatch(commit) or (previous.get("sha") and previous["sha"] != commit) or git(dest, "status", "--porcelain"):
        raise ValueError("现有仓库包含修改或其提交与下载锁不同")
    files = git(dest, "ls-tree", "-r", "--name-only", commit, seconds=65).splitlines()
    index = git(dest, "ls-files", "-t").splitlines()
    sparse = any(line.startswith("S ") for line in index)
    checked_out = [line[2:] for line in index if line.startswith("H ")]
    analysis = ROOT / "analysis" / dest.name
    analysis.mkdir(parents=True, exist_ok=True)
    (analysis / "source_tree.txt").write_text("\n".join(files) + "\n")
    (analysis / "source_scope.txt").write_text("\n".join(checked_out) + "\n")
    return dict(record, state="downloaded", sha=commit, tracked_files=len(files),
                checkout_mode="sparse" if sparse else "full", checked_out_files=len(checked_out),
                path=str(dest.relative_to(ROOT)), fetched_at=previous.get("fetched_at", now()))


def download(ids, allow_large, force_sparse, workers, includes):
    """分批下载已确认且无重复的项目，只更新自有清单。"""
    manifest = read_json("resolved_manifest.json", {"records": []})
    records = [row for row in manifest["records"] if row["status"] == "new_verified"]
    selected = [row for row in records if not ids or row["record_id"] in ids or row["project_id"] in ids]
    existing = read_json("download_log.json", {})
    sources = read_json("source_scope.json", {})
    (ROOT / "repos").mkdir(exist_ok=True)
    with ThreadPoolExecutor(max_workers=workers) as pool:
        pending = [pool.submit(checkout, row, existing.get(row["project_id"], {}), allow_large, sources, force_sparse, includes)
                   for row in selected]
        for future in as_completed(pending):
            record = future.result()
            existing[record["project"]] = record
            write_json("download_log.json", existing)
            print(record["project"], record["state"], record.get("checkout_mode", ""),
                  record.get("sha", ""), record.get("reason", ""), flush=True)


def main():
    """执行公开身份核验或仅源码下载。"""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["resolve", "baseline", "download"])
    parser.add_argument("--ids", nargs="*", default=[])
    parser.add_argument("--allow-large", action="store_true")
    parser.add_argument("--sparse", action="store_true", help="只检出学习与用例所需的源码文件")
    parser.add_argument("--include", nargs="+", help="给单个已检出的稀疏仓库补充用例目录")
    parser.add_argument("--workers", type=int, choices=range(1, 9), default=6, metavar="1–8")
    args = parser.parse_args()
    if args.action == "download":
        if args.include and len(args.ids) != 1:
            parser.error("--include 需要通过 --ids 指定一个仓库")
        cache = ROOT / "cache"
        cache.mkdir(exist_ok=True)
        with (cache / "download.lock").open("a") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
            download(set(args.ids), args.allow_large, args.sparse, args.workers, args.include or [])
    else:
        resolve(only_baseline=args.action == "baseline")


if __name__ == "__main__":
    main()
