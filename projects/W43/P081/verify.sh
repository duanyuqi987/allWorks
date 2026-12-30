#!/usr/bin/env bash
set -euo pipefail
phase=${1:-official}
root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../../.." && pwd -P)
case "$phase" in
    upstream-test)
        bash "$root/tools/run-check.sh" W43 P081 "$phase" 270 -- bash -euc '
            export GOTOOLCHAIN=local GOMODCACHE="$EW_ROOT/cache/go-mod-127" GOCACHE="$EW_ROOT/cache/go-build-127"
            cd "$EW_REPO"
            "$EW_ROOT/envs/tools/go1.27.5/go/bin/go" test -v -p 3 -count=1 ./pkg/buffer ./pkg/lockdown
        '
        ;;
    official|contract)
        bash "$root/tools/run-check.sh" W43 P081 "$phase" 90 -- \
          unshare --user --map-root-user --net --kill-child bash -euc '
            mcp="$EW_ROOT/envs/P081/$(git -C "$EW_REPO" rev-parse HEAD)/bin/github-mcp-server"
            export GITHUB_PERSONAL_ACCESS_TOKEN=allworks-fixture
            exec /usr/bin/python3 "$EW_ROOT/tools/probe-mcp-stdio.py" --required list_issues \
              --forbidden add_issue_comment --forbidden issue_write -- "$mcp" stdio --read-only --toolsets issues
          '
        ;;
    *) exit 2 ;;
esac
