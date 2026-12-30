#!/usr/bin/env bash
set -euo pipefail

phase=${1:-official}
case "$phase" in
    official|contract|upstream-test) ;;
    *) exit 2 ;;
esac
root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../../.." && pwd -P)
bash "$root/tools/run-check.sh" W39 P073 "$phase" 105 -- \
  unshare --user --map-root-user --net --kill-child bash -euc '
    python="$EW_ROOT/envs/P073/$(git -C "$EW_REPO" rev-parse HEAD)/bin/python"
    if [[ "$1" == upstream-test ]]; then
      cd "$EW_REPO"
      exec "$python" -m pytest --noconftest -o addopts="" -p no:cacheprovider -q \
          tests/test_backend_html.py -k "math_span or code_blocks or hyperlink"
    fi
    "$python" "$EW_ROOT/projects/W39/P073/document_case.py"
    sha256sum "$EW_RUN_DIR/inventory.html" > "$EW_RUN_DIR/inputs.sha256"
  ' bash "$phase"
