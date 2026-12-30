#!/usr/bin/env bash
set -euo pipefail

project=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)
root=$(cd -- "$project/../../.." && pwd -P)
phase=${1:-official}
case "$phase" in
    prepare)
        [[ $# == 1 ]]
        exec bash "$root/tools/run-check.sh" W14 P017 build 480 -- bash "$project/prepare-isaacsim45.sh"
        ;;
    env|official|upstream-test) [[ $# -le 1 ]] ;;
    contract) [[ $# == 2 ]] ;;
    *) printf '用法：bash %s {prepare|env|official|upstream-test|contract 正式运行目录名}\n' "$0" >&2; exit 2 ;;
esac

exec bash "$root/tools/run-check.sh" W14 P017 "$phase" 480 -- bash "$project/run-isaacsim45.sh" "$phase" "${@:2}"
