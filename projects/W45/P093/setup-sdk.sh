#!/usr/bin/env bash
set -euo pipefail
# 从锁定上游副本安装 SDK 与 Core 的依赖。
rev=$(git -C "$EW_REPO" rev-parse HEAD)
src="$EW_ROOT/cache/P093/$rev"
env_root="$EW_ROOT/envs/P093/$rev"
mkdir -p "$EW_ROOT/cache/P093" "$env_root"
if [[ ! -d "$src/.git" ]]; then
    git clone --no-hardlinks --no-checkout "$EW_REPO" "$src"
    git -C "$src" checkout --detach "$rev"
fi
export COREPACK_HOME="$env_root/corepack" COREPACK_ENABLE_DOWNLOAD_PROMPT=0 CI=true
cd "$src"
node --version
corepack pnpm --version
corepack pnpm install --filter '@trigger.dev/sdk...' --filter '@trigger.dev/redis-worker...' --store-dir "$env_root/pnpm-store" --frozen-lockfile --ignore-scripts
sha256sum pnpm-lock.yaml > "$EW_RUN_DIR/inputs.sha256"
