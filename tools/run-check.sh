#!/usr/bin/env bash
set -euo pipefail
root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd -P)
(( $# >= 6 )) || { printf 'usage: run-check.sh Wxx Pxxx PHASE SECONDS -- COMMAND [ARG ...]\n' >&2; exit 2; }
week=$1 project=$2 phase=$3 seconds=$4 separator=$5
shift 5
[[ "$separator" == -- && "$week" =~ ^W[0-9]{2}$ && "$project" =~ ^P[0-9]{3}$ ]]
[[ "$phase" =~ ^(fetch|env|build|official|upstream-test|contract|offline)$ ]]
[[ "$seconds" =~ ^[1-9][0-9]*$ ]]
awk -F '\t' -v w="$week" -v p="$project" '
    $1 == w && $2 == p { found=1 }
    END { exit !found }
' "$root/state/queue.tsv"

record="$root/projects/$week/$project"
repo="$root/upstream/$week/$project"
if [[ "$phase" != fetch && -f "$record/checkout.json" ]]; then
    repo=$(/usr/bin/python3 - "$root" "$record/checkout.json" "$repo" <<'PY'
import json
from pathlib import Path
import sys

root, checkout, default = map(Path, sys.argv[1:])
selected = (root / json.loads(checkout.read_text()).get("repo_path", default)).resolve()
if not selected.is_relative_to(root / "upstream"):
    raise SystemExit("checkout path is outside the upstream directory")
print(selected)
PY
    )
fi
parent="$root/runs/$week/$project"
mkdir -p -- "$record" "$parent"
run=$(mktemp -d "$parent/$(date -u +%Y%m%dT%H%M%SZ)-$phase.XXXXXX")
export EW_ROOT="$root" EW_RUN_DIR="$run" EW_REPO="$repo"
export EW_PROJECT="$project"
unset PYTHONPATH PYTHONHOME
export PYTHONNOUSERSITE=1 PYTHONDONTWRITEBYTECODE=1
printf '%s\t%s\t%s\t%s\n' "$week" "$project" "$phase" "$(date -Is)" > "$run/start.tsv"
printf '%q ' "$@" > "$run/argv.sh"
printf '\n' >> "$run/argv.sh"
if [[ -d "$repo/.git" ]]; then
    git -C "$repo" rev-parse HEAD > "$run/commit.txt"
fi

cd -- "$record"
if timeout --kill-after=10s "${seconds}s" "$@" > "$run/stdout.log" 2> "$run/stderr.log"; then
    rc=0
else
    rc=$?
fi
printf '%s\n' "$rc" > "$run/exit-code.txt"
date -Is > "$run/finished.txt"
printf 'run=%s exit=%s\n' "$run" "$rc"
exit "$rc"
