#!/usr/bin/env bash
set -euo pipefail
root=$(cd -- "$(dirname -- "$0")/.." && pwd -P)
(( $# >= 3 )) || { printf 'usage: run-foundation.sh WEEK PHASE COMMAND [ARG ...]\n' >&2; exit 2; }
week=$1
phase=$2
shift 2
[[ "$week" =~ ^W(0[0-4]|4[78])$ && "$phase" =~ ^[a-z-]+$ ]]
mkdir -p "$root/runs/$week"
run=$(mktemp -d "$root/runs/$week/$(date -u +%Y%m%dT%H%M%SZ)-$phase.XXXXXX")
export EW_ROOT="$root" EW_RUN_DIR="$run" PYTHONNOUSERSITE=1 PYTHONDONTWRITEBYTECODE=1
unset PYTHONPATH PYTHONHOME
printf '%q ' "$@" > "$run/argv.sh"
printf '\n' >> "$run/argv.sh"
date -Is > "$run/start.txt"
cd -- "$root"
if timeout --kill-after=10s 300s "$@" > "$run/stdout.log" 2> "$run/stderr.log"; then
    rc=0
else
    rc=$?
fi
printf '%s\n' "$rc" > "$run/exit-code.txt"
date -Is > "$run/finished.txt"
printf 'run=%s exit=%s\n' "$run" "$rc"
exit "$rc"
