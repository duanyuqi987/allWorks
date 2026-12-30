#!/usr/bin/env bash
set -euo pipefail
root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd -P)
(( $# >= 5 )) || { printf 'usage: run-check.sh Pxxx PHASE SECONDS -- COMMAND [ARG ...]\n' >&2; exit 2; }
project=$1 phase=$2 limit=$3 separator=$4
shift 4
[[ "$project" =~ ^P[0-9]{3}$ && "$phase" =~ ^(env|build|official|upstream-test|contract|offline)$ ]]
[[ "$limit" =~ ^[1-9][0-9]*$ && "$separator" == -- ]]
week=$(/usr/bin/python3 - "$root/inventory/download_log.json" "$project" <<'PY'
import json
import re
import sys
with open(sys.argv[1]) as file:
    item = json.load(file)[sys.argv[2]]
assert item["state"] == "downloaded" and re.fullmatch(r"W(?:49|5[0-9]|6[0-4])", item["week"])
print(item["week"])
PY
)
repo="$root/repos/$project"
[[ -d "$repo/.git" && ! -L "$repo" ]]
lab="$root/labs/$project"
parent="$root/runs/$week/$project"
mkdir -p -- "$lab" "$parent"
run=$(mktemp -d "$parent/$(date -u +%Y%m%dT%H%M%SZ)-$phase.XXXXXX")
export EW_ROOT="$root" EW_REPO="$repo" EW_RUN_DIR="$run" EW_PROJECT="$project" EW_LAB="$lab"
export EW_BASE_ROOT=$(dirname -- "$root")
unset PYTHONPATH PYTHONHOME
export PYTHONDONTWRITEBYTECODE=1 PYTHONNOUSERSITE=1
git -C "$repo" rev-parse HEAD > "$run/commit.txt"
printf '%s\t%s\t%s\t%s\n' "$week" "$project" "$phase" "$(date -Is)" > "$run/start.tsv"
printf '%q ' "$@" > "$run/argv.sh"
printf '\n' >> "$run/argv.sh"
cd -- "$lab"
code=0
timeout --kill-after=8s "${limit}s" "$@" > "$run/stdout.log" 2> "$run/stderr.log" || code=$?
printf '%s\n' "$code" > "$run/exit-code.txt"
date -Is > "$run/finished.txt"
printf 'run=%s exit=%s\n' "$run" "$code"
exit "$code"
