#!/usr/bin/env bash
set -euo pipefail

commit=1eb6642e3f3fdfb7fb13a9794fd6a2dd93ea0e7d
bundle="$EW_ROOT/assets/P130/$commit"
paths=(unitree_robots/go2 unitree_robots/g1)
[[ $(git -C "$EW_REPO" rev-parse HEAD) == "$commit" ]]
export GIT_TERMINAL_PROMPT=0 LC_ALL=C

# 从固定提交生成模型文件清单，再逐一核对物化文件的 Git blob。
verify_bundle() {
    local target=$1 mode object digest name
    while read -r mode object digest name; do
        [[ "$object" == blob && -f "$target/$name" ]]
        [[ "$(git hash-object --no-filters -- "$target/$name")" == "$digest" ]]
    done < "$EW_RUN_DIR/model-files.txt"
}

git -C "$EW_REPO" ls-tree -r "$commit" -- "${paths[@]}" > "$EW_RUN_DIR/model-files.txt"
if [[ ! -d "$bundle" ]]; then
    # 一次性取回稀疏检出省略的模型对象，保持上游工作树原样。
    awk '{print $3}' "$EW_RUN_DIR/model-files.txt" | sort -u > "$EW_RUN_DIR/required-model-objects.txt"
    git -C "$EW_REPO" cat-file --batch-all-objects --batch-check='%(objectname)' |
        sort -u > "$EW_RUN_DIR/local-objects.txt"
    comm -23 "$EW_RUN_DIR/required-model-objects.txt" "$EW_RUN_DIR/local-objects.txt" > "$EW_RUN_DIR/missing-model-objects.txt"
    if [[ -s "$EW_RUN_DIR/missing-model-objects.txt" ]]; then
        git -C "$EW_REPO" -c gc.auto=0 fetch --no-tags --no-write-fetch-head \
            --filter=blob:none --stdin origin < "$EW_RUN_DIR/missing-model-objects.txt"
    fi
    models_dir=$(dirname -- "$bundle")
    mkdir -p -- "$models_dir"
    staged=$(mktemp -d "$models_dir/models.XXXXXX")
    /usr/bin/python3 - "$EW_REPO" "$EW_RUN_DIR/model-files.txt" "$staged" <<'PY'
from pathlib import Path
from subprocess import check_output
import sys

repo, manifest, staged = map(Path, sys.argv[1:])
for line in manifest.read_text().splitlines():
    record, relative = line.split("\t", 1)
    mode, kind, digest = record.split()
    output = staged / relative
    assert kind == "blob" and mode == "100644" and output.resolve().is_relative_to(staged.resolve())
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(check_output(["git", "-C", str(repo), "cat-file", "blob", digest]))
PY
    verify_bundle "$staged"
    if ! mv -T -- "$staged" "$bundle"; then
        verify_bundle "$bundle"
    fi
else
    verify_bundle "$bundle"
fi
printf 'commit=%s bundle=%s verified_model_files=%s\n' "$commit" "$bundle" "$(wc -l < "$EW_RUN_DIR/model-files.txt")"
