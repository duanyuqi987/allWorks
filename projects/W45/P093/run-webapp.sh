#!/usr/bin/env bash
set -euo pipefail
# 启动官方 Web 应用的独立数据依赖，然后在容器回环地址查询。
cd "$EW_RUN_DIR"
umask 077
run_suffix="${EW_RUN_DIR##*.}"
export P093_GROUP="allworks-p093-${run_suffix,,}"
stack="$EW_REPO/hosting/docker"
cp "$stack/.env.example" local.env
cat >> local.env <<'ENVIRONMENT'
APP_ORIGIN=http://webapp:3000
LOGIN_ORIGIN=http://webapp:3000
API_ORIGIN=http://webapp:3000
DEV_OTEL_EXPORTER_OTLP_ENDPOINT=http://webapp:3000/otel
REALTIME_STREAMS_DEFAULT_VERSION=v1
POSTGRES_DB=main
RUN_REPLICATION_ENABLED=0
RESTART_POLICY=no
ENVIRONMENT
for key in SESSION_SECRET MAGIC_LINK_SECRET ENCRYPTION_KEY PROVIDER_SECRET COORDINATOR_SECRET \
    MANAGED_WORKER_SECRET POSTGRES_PASSWORD CLICKHOUSE_PASSWORD OBJECT_STORE_SECRET_ACCESS_KEY; do
    printf '%s=%s\n' "$key" "$(openssl rand -hex 16)" >> local.env
done
compose=(docker compose --env-file "$PWD/local.env" -p "$P093_GROUP" \
    -f "$stack/webapp/docker-compose.yml" -f "$EW_ROOT/projects/W45/P093/compose-isolated.yml")
# 停止和删除本次命名的服务与测试卷。
cleanup() {
    "${compose[@]}" logs --no-color > compose.log 2>&1 || true
    "${compose[@]}" down --timeout 4 --volumes > compose-down.log 2>&1 || true
    rm -f -- local.env
}
trap cleanup EXIT
"${compose[@]}" config --format json | /usr/bin/python3 -c '
import json, sys
cfg = json.load(sys.stdin)
active = [cfg["services"][key] for key in ["webapp", "postgres", "redis", "clickhouse"]]
assert all(not service.get("ports") and not service.get("privileged") for service in active)
assert all(item.get("internal") for item in cfg["networks"].values())
assert all("docker.sock" not in str(service.get("volumes")) for service in active)
print("isolated compose configuration verified")
'
"${compose[@]}" up -d --pull never webapp > compose-up.log 2>&1
for _ in {1..65}; do
    if "${compose[@]}" exec -T webapp node -e '
        fetch("http://127.0.0.1:3000/healthcheck")
          .then(r => { if (!r.ok) process.exit(1); return r.text(); })
          .then(t => console.log(t)).catch(() => process.exit(1));
    ' > health.txt 2>/dev/null; then break; fi
    sleep 2
done
test -s health.txt
cat health.txt
