#!/usr/bin/env bash
set -euo pipefail
# 复制固定组件并安装锁文件限定依赖，所有缓存留在本项目。
component="$1"
case "$component" in
    api|playwright-service-ts) ;;
    *) exit 2 ;;
esac
rev=$(git -C "$EW_REPO" rev-parse HEAD)
root="$EW_ROOT/envs/P070/$rev"
src="$EW_ROOT/cache/P070/$rev/$component"
mkdir -p "$root" "$src"
cp -a "$EW_REPO/apps/$component/." "$src/"
export COREPACK_HOME="$root/corepack" npm_config_cache="$root/npm-cache"
export COREPACK_ENABLE_DOWNLOAD_PROMPT=0 CI=true
cd "$src"
node --version
corepack pnpm --version
corepack pnpm install --store-dir "$root/pnpm-store" --frozen-lockfile --ignore-scripts
sha256sum package.json pnpm-lock.yaml > "$EW_RUN_DIR/inputs.sha256"
if [[ "$component" == playwright-service-ts ]]; then
    corepack pnpm run build
    export PLAYWRIGHT_BROWSERS_PATH="$root/playwright-browsers"
    corepack pnpm exec playwright install chromium --only-shell
fi
