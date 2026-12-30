#!/usr/bin/env bash
set -euo pipefail
# 在专用回环中执行上游浏览器服务的 POST /scrape。
ip link set lo up
rev=$(git -C "$EW_REPO" rev-parse HEAD)
component="$EW_ROOT/cache/P070/$rev/playwright-service-ts"
root="$EW_ROOT/envs/P070/$rev"
cd "$EW_RUN_DIR"
mkdir -p site home
export XDG_CONFIG_HOME="$PWD/home" XDG_CACHE_HOME="$PWD/home"
export PORT=17112 ALLOW_LOCAL_WEBHOOKS=true BLOCK_MEDIA=true MAX_CONCURRENT_PAGES=2
export PLAYWRIGHT_BROWSERS_PATH="$root/playwright-browsers"
unset HTTP_PROXY HTTPS_PROXY ALL_PROXY http_proxy https_proxy all_proxy     PROXY_SERVER PROXY_USERNAME PROXY_PASSWORD FIRECRAWL_API_KEY
cat > site/index.html <<'HTML'
<!doctype html>
<html lang="en">
<meta charset="UTF-8">
<title>Local Firecrawl fixture</title>
<body><main id="content"></main>
<script>
document.querySelector('#content').textContent = 'AllWorks browser fixture rendered';
</script>
</body>
</html>
HTML
/usr/bin/python3 -m http.server 17110 --bind 127.0.0.1 --directory "$PWD/site" > site.log 2>&1 &
site_pid=$!
node "$component/dist/api.js" > browser-service.log 2>&1 &
browser_pid=$!
# 关闭本次启动的服务与浏览器。
cleanup() {
    kill -KILL "$browser_pid" "$site_pid" 2>/dev/null || true
    wait "$browser_pid" "$site_pid" 2>/dev/null || true
}
trap cleanup EXIT
for _ in {1..44}; do
    if curl --silent --fail --max-time 2 http://127.0.0.1:17112/health > health.json; then break; fi
    kill -0 "$site_pid" "$browser_pid"
    sleep .25
done
test -s health.json
if [[ "${1:-}" == invalid ]]; then
    status=$(curl --silent --show-error -o invalid.json -w '%{http_code}' --max-time 10 \
        -H 'Content-Type: application/json' -d '{}' http://127.0.0.1:17112/scrape)
    test "$status" = 400
    /usr/bin/python3 -c 'import json; print(json.load(open("invalid.json"))["error"]); assert json.load(open("invalid.json"))["error"] == "URL is required"'
    exit
fi
curl --silent --show-error --fail --max-time 22 -o response.json \
    -H 'Content-Type: application/json' \
    -d '{"url":"http://127.0.0.1:17110/index.html","timeout":15000,"check_selector":"#content"}' \
    http://127.0.0.1:17112/scrape
/usr/bin/python3 - <<'PYTHON'
import json
from pathlib import Path

health = json.loads(Path("health.json").read_text())
result = json.loads(Path("response.json").read_text())
markup = result["content"]
assert health["status"] == "healthy"
assert result["pageStatusCode"] == 200
assert result["url"] == "http://127.0.0.1:17110/index.html"
assert '<main id="content">AllWorks browser fixture rendered</main>' in markup
print(json.dumps({
    "health": health["status"], "page_status": result["pageStatusCode"],
    "response_chars": len(markup), "rendered_marker": True,
}, ensure_ascii=False))
PYTHON
sha256sum "$component/dist/api.js" site/index.html response.json > inputs.sha256
