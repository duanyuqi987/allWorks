#!/usr/bin/env bash
set -euo pipefail

lab=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)
root=$(cd -- "$lab/../.." && pwd -P)
runner="$root/scripts/run-check.sh"
phase=${1:-all}

case "$phase" in
    offline)
        exec bash "$runner" P101 offline 30 -- /usr/bin/python3 -B -m unittest -v test_drop_reference
        ;;
    env|official|contract|upstream-test)
        exec bash "$runner" P101 "$phase" 180 -- bash "$lab/run-runtime.sh" "$phase"
        ;;
    all)
        for check in env offline official contract upstream-test; do
            bash "$lab/verify.sh" "$check"
        done
        ;;
    *)
        printf '用法：bash %s {all|env|offline|official|contract|upstream-test}\n' "$0" >&2
        exit 2
        ;;
esac
