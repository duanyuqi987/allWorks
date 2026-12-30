#!/usr/bin/env bash
set -euo pipefail
phase=${1:-contract}
case "$phase" in
    contract|upstream-test) ;;
    *) exit 2 ;;
esac
root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../../.." && pwd -P)
bash "$root/tools/run-check.sh" W44 P087 "$phase" 180 -- \
  unshare --user --map-root-user --net --kill-child bash -euc '
    ip link set lo up
    unset HTTP_PROXY HTTPS_PROXY ALL_PROXY http_proxy https_proxy all_proxy
    unset E2B_API_KEY E2B_ACCESS_TOKEN E2B_API_URL E2B_DOMAIN
    python="$EW_ROOT/envs/P087/$(git -C "$EW_REPO" rev-parse HEAD)/bin/python"
    if [[ "$1" == upstream-test ]]; then
      cd "$EW_REPO/packages/python-sdk"
      exec "$python" -m pytest -p no:cacheprovider -o addopts="" -q \
        tests/test_connection_config.py tests/test_api_client_transport.py \
        tests/test_rate_limit_retry_transport.py tests/test_envd_codec.py
    fi
    exec "$python" "$EW_ROOT/projects/W44/P087/lifecycle_case.py"
  ' bash "$phase"
