#!/usr/bin/env bash
set -euo pipefail

lab=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)
root=$(cd -- "$lab/../.." && pwd -P)
runner="$root/scripts/run-check.sh"
phase=${1:-all}

case "$phase" in
    sources)
        exec bash "$runner" P126 build 150 -- bash "$lab/prepare-sources.sh"
        ;;
    env|build|official|offline|contract)
        exec bash "$runner" P126 "$phase" 160 -- bash "$lab/container-check.sh" "$phase"
        ;;
    all)
        for check in sources env build offline official contract; do
            bash "$lab/verify.sh" "$check"
        done
        ;;
    *)
        printf '用法：bash %s {all|sources|env|build|offline|official|contract}\n' "$0" >&2
        exit 2
        ;;
esac
