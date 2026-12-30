#!/usr/bin/env bash
set -euo pipefail
# 运行仅在内部 Docker 网络可达的官方 API 与合成网页。
cd "$EW_RUN_DIR"
mkdir -p site
cat > site/index.html <<'HTML'
<!doctype html>
<html lang="en"><meta charset="utf-8"><title>AllWorks fixture</title>
<body><main><h1>AllWorks API fixture</h1><p>Local synthetic content.</p></main></body></html>
HTML
export P070_FIXTURE_DIR="$PWD/site"
rev=$(git -C "$EW_REPO" rev-parse HEAD)
export P070_API_IMAGE="${P070_API_IMAGE:-allworks-p070-api:${rev:0:7}}"
export P070_REDIS_IMAGE="${P070_REDIS_IMAGE:-redis@sha256:7c001f908c1ff6b7cb87fabf75dce17abea4de0f4a4a1e26d94a43a7c2a4ddb2}"
export P070_RABBIT_IMAGE="${P070_RABBIT_IMAGE:-rabbitmq@sha256:e582c0bc7766f3342496d8485efb5a1df782b5ce3886ad017e2eaae442311f69}"
export P070_PG_IMAGE="${P070_PG_IMAGE:-ghcr.io/firecrawl/nuq-postgres@sha256:c2e33ff3b8d462800132cb4d9d00ea0069fb046784a85b471293931386b35fc5}"
run_suffix="${EW_RUN_DIR##*.}"
compose=(docker compose --env-file /dev/null -p "allworks-p070-${run_suffix,,}" -f "$EW_ROOT/projects/W38/P070/compose-loopback.yaml")
# 只清理本次专用 Compose 项目及其测试数据库。
cleanup() {
    "${compose[@]}" logs --no-color > compose.log 2>&1 || true
    "${compose[@]}" down --volumes --remove-orphans > compose-down.log 2>&1 || true
}
trap cleanup EXIT
for image in "$P070_API_IMAGE" "$P070_REDIS_IMAGE" "$P070_RABBIT_IMAGE" "$P070_PG_IMAGE"; do
    docker image inspect --format '{{.Id}} {{json .RepoDigests}}' "$image"
done > images.lock
"${compose[@]}" up -d --pull never > compose-up.log 2>&1
for _ in {1..45}; do
    if "${compose[@]}" exec -T api curl --silent --fail --max-time 2 http://127.0.0.1:3002/health/liveness > health.json; then break; fi
    sleep 2
done
test -s health.json
"${compose[@]}" exec -T api curl --silent --show-error --max-time 40 -H "Content-Type: application/json" \
    -d '{"url":"http://fixture:8080/index.html","formats":["markdown"],"timeout":30000}' \
    http://127.0.0.1:3002/v2/scrape > response.json
/usr/bin/python3 - <<'PYTHON'
import json
from pathlib import Path

result = json.loads(Path("response.json").read_text())
assert result.get("success") is True, result
markdown = result["data"]["markdown"]
assert "AllWorks API fixture" in markdown, markdown
assert "Local synthetic content." in markdown, markdown
print(json.dumps({"success": True, "markdown_chars": len(markdown)}))
PYTHON
sha256sum site/index.html response.json > inputs.sha256
