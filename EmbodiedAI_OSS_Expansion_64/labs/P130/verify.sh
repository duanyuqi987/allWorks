#!/usr/bin/env bash
set -euo pipefail

lab=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)
root=$(cd -- "$lab/../.." && pwd -P)
runner="$root/scripts/run-check.sh"
phase=${1:-all}

case "$phase" in
    models|bridge|sdk2py)
        declare -A preparation=(
            [models]=prepare-models.sh [bridge]=build-bridge.sh [sdk2py]=prepare-sdk2py.sh
        )
        exec bash "$runner" P130 build 240 -- bash "$lab/${preparation[$phase]}"
        ;;
    env|offline|official|contract|upstream-test)
        exec bash "$runner" P130 "$phase" 90 -- bash "$lab/check-phase.sh" "$phase"
        ;;
    all)
        for check in models env offline official bridge contract sdk2py upstream-test; do
            bash "$lab/verify.sh" "$check"
        done
        ;;
    *)
        printf '用法：bash %s {all|models|bridge|sdk2py|env|offline|official|contract|upstream-test}\n' "$0" >&2
        exit 2
        ;;
esac
