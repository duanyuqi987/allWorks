#!/usr/bin/env bash
set -euo pipefail
# 执行上游 retry.onThrow 文档案例的脱网逻辑和终止断言。
rev=$(git -C "$EW_REPO" rev-parse HEAD)
fixture="$EW_ROOT/envs/P093/$rev/cli"
cp "$EW_ROOT/projects/W45/P093/retry-case.mjs" "$fixture/retry-case.mjs"
cd "$fixture"
node retry-case.mjs
sha256sum package-lock.json retry-case.mjs > "$EW_RUN_DIR/inputs.sha256"
