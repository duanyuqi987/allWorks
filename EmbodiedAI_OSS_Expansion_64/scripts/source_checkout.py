"""检出公开 Git 仓库，并按固定提交补齐用于学习和测试的源码。"""

from collections import namedtuple
import os
from pathlib import Path
import re
import subprocess
import tempfile


Blob = namedtuple("Blob", "sha path")
SHA = re.compile(r"[0-9a-f]{40}")
SAFE_PATH = re.compile(r"[A-Za-z0-9_.@+/-]+")
SOURCE_SUFFIXES = {
    ".c", ".cc", ".cpp", ".cu", ".h", ".hh", ".hpp", ".in", ".py", ".rs",
    ".ts", ".js", ".m", ".cmake", ".sh", ".xml", ".sdf", ".wbt", ".urdf",
    ".toml", ".yaml", ".yml", ".json", ".cfg", ".ini", ".md", ".rst", ".txt",
}
SOURCE_ROOTS = {"src", "source", "include", "lib", "controllers", "control", "api", "firmware"}
ENTRY_ROOTS = {"examples", "sample", "samples", "scripts", "test", "tests", "doc", "docs"}
ASSET_DIRS = {"data", "asset", "assets", "meshes", "images", "models", "textures", "vendor", "third_party"}


def git(cwd, *args, seconds=35, stdin=None):
    """使用直接公开 HTTPS，并在超时后回收 Git 子进程。"""
    env = dict(os.environ, GIT_TERMINAL_PROMPT="0", GIT_LFS_SKIP_SMUDGE="1",
               GIT_CONFIG_GLOBAL="/dev/null", GIT_CONFIG_SYSTEM="/dev/null")
    command = [
        "timeout", "--kill-after=4s", str(seconds), "git",
        "-c", "http.proxy=", "-c", "http.version=HTTP/1.1", "-c", "core.hooksPath=/dev/null",
        "-c", "credential.helper=", "-c", "protocol.file.allow=never",
        "-c", "fetch.recurseSubmodules=false", "-c", "submodule.recurse=false",
        *args,
    ]
    result = subprocess.run(command, cwd=cwd, env=env, input=stdin, text=True,
                            capture_output=True, errors="surrogateescape")
    if result.returncode:
        message = result.stderr.strip()[-550:]
        raise RuntimeError(f"Git {args[0]} 退出 {result.returncode}，限时 {seconds}s。{message}")
    return result.stdout.strip()


def resolve(root, url, pin):
    """通过公开 Git 引用确认版本，Git 标签有注解时取其提交。"""
    if pin:
        ref = pin["ref"]
        git(root, "check-ref-format", ref)
        refs = dict((name, sha) for sha, name in (line.split() for line in
                    git(root, "ls-remote", url, ref, f"{ref}^{{}}").splitlines()))
        revision = refs.get(f"{ref}^{{}}", refs.get(ref, ""))
        if revision != pin["sha"]:
            raise ValueError(f"发行版引用 {ref} 返回 {revision}，与固定提交不符")
    else:
        refs = git(root, "ls-remote", "--symref", url, "HEAD")
        match = re.search(r"(?m)^([0-9a-f]{40})\s+HEAD$", refs)
        ref = "HEAD"
        revision = match[1] if match else ""
    if not SHA.fullmatch(revision):
        raise ValueError("上游未提供可固定的 Git 提交")
    return ref, revision


def fetch_revision(repo, ref, revision, partial):
    """获取指定引用并检查实际 Git 对象等于已证实的提交。"""
    args = ["fetch", "--depth=1", "--no-tags", "--no-recurse-submodules"]
    if partial:
        args.append("--filter=tree:0")
        git(repo, "config", "remote.origin.promisor", "true")
        git(repo, "config", "remote.origin.partialclonefilter", "tree:0")
    git(repo, *args, "origin", ref, seconds=70 if partial else 135)
    if git(repo, "rev-parse", "FETCH_HEAD^{commit}") != revision:
        git(repo, *args, "origin", revision, seconds=70)
        if git(repo, "rev-parse", "FETCH_HEAD^{commit}") != revision:
            raise ValueError("本次获取的提交与公开引用记录不符")


def regular_blobs(repo, revision):
    """读取实际 Git 树，选择普通文件并保留原始 Git blob 标识。"""
    tree = git(repo, "ls-tree", "-r", "-z", revision, seconds=85)
    for line in tree.rstrip("\0").split("\0"):
        metadata, name = line.split("\t", 1)
        mode, kind, sha = metadata.split()
        if kind == "blob" and mode in ("100644", "100755") and SAFE_PATH.fullmatch(name):
            yield Blob(sha, name)


def priority(path, scopes):
    """保留能直接定位许可证、构建入口、案例和关键实现的文件。"""
    for index, prefix in enumerate(scopes):
        if path == prefix or path.startswith(prefix.rstrip("/") + "/"):
            return index
    parts = path.split("/")
    file = parts[-1]
    root_doc = len(parts) == 1 and file.upper().startswith(("README", "LICENSE", "COPYING", "NOTICE"))
    if root_doc or file in ("CMakeLists.txt", "package.xml", "pyproject.toml", "Makefile", "Cargo.toml"):
        return len(scopes)
    if path.startswith(".github/workflows/"):
        return len(scopes) + 1
    if Path(file).suffix.lower() not in SOURCE_SUFFIXES or ASSET_DIRS.intersection(parts[:-1]):
        return None
    if parts[0] in ENTRY_ROOTS:
        return len(scopes) + 2
    if parts[0] in SOURCE_ROOTS:
        return len(scopes) + 3
    return len(scopes) + 4


def selected_blobs(repo, revision, scopes):
    """限制通用稀疏检出的体积，同时优先保留用例指定路径。"""
    candidates = [(priority(blob.path, scopes), blob) for blob in regular_blobs(repo, revision)]
    ranked = sorted((rank, blob.path.count("/"), blob.path, blob) for rank, blob in candidates if rank is not None)
    return [blob for rank, _, _, blob in ranked[:160]]


def fetch_blobs(repo, ids):
    """小批量获取 Git blob，网络中断时缩小批量重试。"""
    args = ("-c", "fetch.negotiationAlgorithm=noop", "fetch", "origin",
            "--no-tags", "--no-write-fetch-head", "--recurse-submodules=no", "--filter=blob:none", "--stdin")
    try:
        git(repo, *args, stdin="\n".join(ids) + "\n", seconds=38)
    except RuntimeError:
        if len(ids) == 1:
            git(repo, *args, stdin=ids[0] + "\n", seconds=70)
        else:
            middle = len(ids) // 2
            fetch_blobs(repo, ids[:middle])
            fetch_blobs(repo, ids[middle:])


def materialize(repo, files):
    """获取目标文件的 Git 对象并更新稀疏索引。"""
    if not files:
        raise ValueError("固定提交没有可安全检出的源码文件")
    local = set(git(repo, "cat-file", "--batch-all-objects", "--batch-check=%(objectname)").splitlines())
    missing = list(dict.fromkeys(blob.sha for blob in files if blob.sha not in local))
    for start in range(0, len(missing), 20):
        fetch_blobs(repo, missing[start:start + 20])
    git(repo, "sparse-checkout", "set", "--no-cone", "--stdin",
        stdin="".join(f"/{blob.path}\n" for blob in files))


def checkout_sparse(repo, revision, scopes):
    """检出文件清单完全可核对的源码子集，原始 Git 树保持可读。"""
    materialize(repo, selected_blobs(repo, revision, scopes))
    git(repo, "checkout", "--detach", revision, seconds=80)


def expand_sources(repo, revision, prefixes):
    """按用户的复现目录补齐源码与文本资源，并保留已有文件范围。"""
    if git(repo, "status", "--porcelain") or git(repo, "rev-parse", "HEAD") != revision:
        raise ValueError("扩展前的工作树包含修改或提交与锁不符")
    if not all(SAFE_PATH.fullmatch(p) for p in prefixes):
        raise ValueError("源码目录参数包含无效字符")
    existing = {line[2:] for line in git(repo, "ls-files", "-t").splitlines() if line.startswith("H ")}
    all_files = list(regular_blobs(repo, revision))
    selected = [b for b in all_files if b.path in existing or any(
        b.path == p or (b.path.startswith(p.rstrip("/") + "/") and Path(b.path).suffix in SOURCE_SUFFIXES)
        for p in prefixes
    )]
    materialize(repo, selected)


def fetch_checkout(destination, url, ref, revision, partial, scopes):
    """在目标目录旁准备真实浅检出，校验之后再发布。"""
    with tempfile.TemporaryDirectory(prefix=f".{destination.name}-", dir=destination.parent) as staging:
        temporary = Path(staging) / "checkout"
        temporary.mkdir()
        git(temporary, "init", "--template=")
        (temporary / ".git/info").mkdir(exist_ok=True)
        git(temporary, "remote", "add", "origin", url)
        fetch_revision(temporary, ref, revision, partial)
        if partial:
            checkout_sparse(temporary, revision, scopes)
        else:
            git(temporary, "checkout", "--detach", revision, seconds=80)
        if git(temporary, "rev-parse", "HEAD") != revision or git(temporary, "status", "--porcelain"):
            raise ValueError("暂存工作树与预期 Git 提交不符")
        temporary.rename(destination)
