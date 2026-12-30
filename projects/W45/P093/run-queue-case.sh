#!/usr/bin/env bash
set -euo pipefail
# 用项目私有 Redis 与官方 Worker 执行合成任务和失败重试。
run_suffix="${EW_RUN_DIR##*.}"
network="allworks-p093-queue-${run_suffix,,}"
rev=$(git -C "$EW_REPO" rev-parse HEAD)
fixture="$EW_ROOT/envs/P093/$rev/queue"
install="$EW_ROOT/projects/W45/P093/queue-case.mjs"
cd "$EW_RUN_DIR"
cp "$install" "$fixture/case.mjs"
export P093_REDIS_PASS="$(openssl rand -hex 16)"
redis=""
docker network create --internal "$network" > network.txt
# 清理当前运行专用 Redis 与网络。
cleanup() {
    if [[ -n "$redis" ]]; then docker rm -f "$redis" >/dev/null 2>&1 || true; fi
    docker network rm "$network" >/dev/null 2>&1 || true
}
trap cleanup EXIT
redis_image=redis@sha256:7c001f908c1ff6b7cb87fabf75dce17abea4de0f4a4a1e26d94a43a7c2a4ddb2
runtime_image="${P093_RUNTIME_IMAGE:-allworks-p070-api:dc89231}"
redis=$(docker run --rm -d --network "$network" --network-alias redis --cap-drop ALL \
    --security-opt=no-new-privileges --cpus 1 --memory 256m "$redis_image" \
    redis-server --save '' --appendonly no --requirepass "$P093_REDIS_PASS")
for _ in {1..25}; do
    if docker exec -e "REDISCLI_AUTH=$P093_REDIS_PASS" "$redis" redis-cli PING | grep -q PONG; then break; fi
    sleep .2
done
docker run --rm --network "$network" --cap-drop ALL --security-opt=no-new-privileges \
    --cpus 2 --memory 768m --user "$(id -u):$(id -g)" -e P093_REDIS_PASS \
    -v "$fixture:/fixture:ro" -w /fixture --entrypoint node "$runtime_image" /fixture/case.mjs
sha256sum "$fixture/package-lock.json" "$fixture/case.mjs" > inputs.sha256
