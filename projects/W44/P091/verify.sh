#!/usr/bin/env bash
set -euo pipefail

phase=${1:-official}
case "$phase" in
    official|contract|upstream-test) ;;
    *) exit 2 ;;
esac
root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../../.." && pwd -P)
bash "$root/tools/run-check.sh" W44 P091 "$phase" 110 -- \
  unshare --user --map-root-user --net --kill-child bash -euc '
    python="$EW_ROOT/envs/P091/$(git -C "$EW_REPO" rev-parse HEAD)/bin/python"
    if [[ "$1" == upstream-test ]]; then
      exec "$python" -m pytest -o addopts="" -p no:cacheprovider -q "$EW_REPO/tests/unit/checks/test_keywords.py"
    fi
    exec "$python" "$EW_ROOT/projects/W44/P091/keyword_case.py"
  ' bash "$phase"
