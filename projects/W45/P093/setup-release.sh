#!/usr/bin/env bash
set -euo pipefail
# 在项目目录准备指定版本的公开发行包。
rev=$(git -C "$EW_REPO" rev-parse HEAD)
mode="$1"
case "$mode" in
    cli) packages=(trigger.dev@4.9.9 @trigger.dev/sdk@4.9.9) ;;
    queue) packages=(@trigger.dev/redis-worker@4.9.9 zod@4.6.7) ;;
    *) exit 2 ;;
esac
destination="$EW_ROOT/envs/P093/$rev/$mode"
mkdir -p "$destination"
cd "$destination"
if [[ ! -f package.json ]]; then
    printf '%s\n' '{"name":"allworks-p093","version":"1.0.0","private":true,"type":"module"}' > package.json
fi
npm --cache "$destination/npm-cache" install --ignore-scripts --no-audit --no-fund --save-exact "${packages[@]}"
if [[ "$mode" == cli ]]; then
    ./node_modules/.bin/trigger --version
else
    node -e 'import("@trigger.dev/redis-worker").then(({Worker, SimpleQueue}) => { if (!Worker || !SimpleQueue) process.exit(1); console.log("worker_ready"); })'
fi
sha256sum package-lock.json > "$EW_RUN_DIR/inputs.sha256"
