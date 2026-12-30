#!/usr/bin/env bash
set -euo pipefail
phase=${1:-official}
case "$phase" in
    env|official|contract|upstream-test) ;;
    *) exit 2 ;;
esac
project=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)
root=$(cd -- "$project/../../.." && pwd -P)
if [[ "$phase" == env ]]; then
    exec bash "$root/tools/run-check.sh" W46 P094 env 600 -- bash "$project/prepare-test.sh"
fi
bash "$root/tools/run-check.sh" W46 P094 "$phase" 295 -- bash -euc '
    set -o pipefail
    image=ghcr.io/coollabsio/coolify@sha256:2a6d994513284cae8b5d8a07ae02f981d78fd286e096a0157a2fd38e482191f4
    if [[ "$1" == upstream-test ]]; then
      commit=$(git -C "$EW_REPO" rev-parse HEAD)
      environment="$EW_ROOT/envs/P094/$commit"
      test_source="$environment/pest-source"
      test_image=$(< "$environment/test-image.id")
      alias_test=tests/Unit/ApplicationNetworkAliasesSyncTest.php
      yaml_test=tests/Unit/ExtractYamlEnvironmentCommentsTest.php
      for path in composer.lock "$alias_test" "$yaml_test"; do
        git -C "$EW_REPO" show "$commit:$path" | cmp -s - "$test_source/$path"
      done
      printf "Test image=%s\n" "$test_image"
      sha256sum "$test_source/$alias_test" "$test_source/$yaml_test"
      exec docker run --rm --network none --user "$(id -u):$(id -g)" \
        --memory 1500m --cpus 3 \
        --mount "type=bind,src=$test_source,dst=/workspace,readonly" --workdir /workspace \
        -e APP_ENV=testing -e TELESCOPE_ENABLED=false --entrypoint php "$test_image" \
        vendor/bin/pest --colors=never --do-not-cache-result "$alias_test" "$yaml_test"
    fi
    commit=$(git -C "$EW_REPO" rev-parse HEAD)
    docker image inspect "$image" >/dev/null 2>&1 || docker pull "$image"
    revision=$(docker image inspect --format '\''{{index .Config.Labels "org.opencontainers.image.revision"}}'\'' "$image")
    [[ "$revision" == "$commit" ]]
    printf "%s %s\n" "$image" "$revision" > "$EW_RUN_DIR/release-image.txt"
    app=allworks-p094-app-${EW_RUN_DIR##*.}
    database=allworks-p094-db-${EW_RUN_DIR##*.}
    redis=allworks-p094-redis-${EW_RUN_DIR##*.}
    network=allworks-p094-${EW_RUN_DIR##*.}
    keys=allworks-p094-keys-${EW_RUN_DIR##*.}
    docker network create --internal "$network"
    cleanup() {
      for name in "$app" "$database" "$redis"; do
        docker logs "$name" > "$EW_RUN_DIR/$name.log" 2>&1 || true
        docker rm -f -v "$name" >/dev/null 2>&1 || true
      done
      docker volume rm "$keys" >/dev/null 2>&1 || true
      docker network rm "$network" >/dev/null
    }
    trap cleanup EXIT
    docker volume create "$keys"
    docker run --rm --network none --user 0:0 --mount "type=volume,src=$keys,dst=/keys" \
      --entrypoint sh "$image" -ec "ssh-keygen -q -t ed25519 -N \"\" -f /keys/id.fixture@host.docker.internal; chown 9999:9999 /keys/id.fixture@host.docker.internal"
    postgres_image=postgres@sha256:c0e9c0e9bac7e4c1834b698217a03ee5c708de30d313c84a506972de0e24b059
    redis_image=redis@sha256:7c001f908c1ff6b7cb87fabf75dce17abea4de0f4a4a1e26d94a43a7c2a4ddb2
    docker image inspect "$postgres_image" >/dev/null 2>&1 || docker pull "$postgres_image"
    docker image inspect "$redis_image" >/dev/null 2>&1 || docker pull "$redis_image"
    docker image inspect --format "{{json .RepoDigests}}" "$postgres_image" "$redis_image" > "$EW_RUN_DIR/database-images.txt"
    secret=$(/usr/bin/python3 -c '\''from secrets import token_hex; print(token_hex(20))'\'')
    key=$(/usr/bin/python3 -c '\''from secrets import token_bytes; from base64 import b64encode; print(b64encode(token_bytes(32)).decode())'\'')
    export POSTGRES_USER=coolify POSTGRES_DB=coolify POSTGRES_PASSWORD="$secret"
    docker run -d --name "$database" --network "$network" --network-alias postgres --memory 640m \
      -e POSTGRES_USER -e POSTGRES_DB -e POSTGRES_PASSWORD "$postgres_image"
    docker run -d --name "$redis" --network "$network" --network-alias redis --memory 160m "$redis_image"
    for attempt in {1..45}; do
      docker exec "$database" pg_isready -h 127.0.0.1 -U coolify -d coolify >/dev/null 2>&1 && break
      sleep .5
    done
    export APP_KEY="base64:$key" APP_ENV=production APP_DEBUG=false
    export DB_HOST=postgres DB_PORT=5432 DB_DATABASE=coolify DB_USERNAME=coolify DB_PASSWORD="$secret"
    export REDIS_HOST=redis PUSHER_APP_ID=fixture PUSHER_APP_KEY=fixture PUSHER_APP_SECRET="$secret"
    export APP_URL=http://127.0.0.1:8080 SELF_HOSTED=true
    docker run -d --name "$app" --network "$network" --memory 1600m --cpus 3 \
      --mount "type=volume,src=$keys,dst=/var/www/html/storage/app/ssh/keys" \
      -e APP_KEY -e APP_ENV -e APP_DEBUG -e APP_URL -e SELF_HOSTED \
      -e DB_HOST -e DB_PORT -e DB_DATABASE -e DB_USERNAME -e DB_PASSWORD \
      -e REDIS_HOST -e PUSHER_APP_ID -e PUSHER_APP_KEY -e PUSHER_APP_SECRET "$image"
    health=""
    for attempt in {1..130}; do
      health=$(docker exec "$app" curl -fsS --max-time 1 http://127.0.0.1:8080/api/health 2>/dev/null || true)
      if [[ "$health" == OK ]] && docker exec "$app" curl -fsS --max-time 1 \
          http://127.0.0.1:6001/up > "$EW_RUN_DIR/reverb.txt" 2>/dev/null; then
        break
      fi
      sleep 1
    done
    [[ "$health" == OK ]]
    [[ $(< "$EW_RUN_DIR/reverb.txt") == "{\"health\":\"OK\"}" ]]
    health_http=$(docker exec "$app" curl -fsS --max-time 5 -o /dev/null \
      -w "%{http_code}" http://127.0.0.1:8080/api/health)
    reverb_http=$(docker exec "$app" curl -fsS --max-time 5 -o /dev/null \
      -w "%{http_code}" http://127.0.0.1:6001/up)
    [[ "$health_http" == 200 && "$reverb_http" == 200 ]]
    docker exec "$database" psql -U coolify -d coolify -Atc "SELECT count(*) FROM migrations" > "$EW_RUN_DIR/migrations.txt"
    docker exec "$database" postgres --version > "$EW_RUN_DIR/database-versions.txt"
    docker exec "$redis" redis-server --version >> "$EW_RUN_DIR/database-versions.txt"
    count=$(cat "$EW_RUN_DIR/migrations.txt")
    [[ "$count" =~ ^[1-9][0-9]*$ ]]
    reply=$health_http
    if [[ "$1" == contract ]]; then
      reply=$(docker exec "$app" curl -sS --max-time 5 -H "Accept: application/json" -o /dev/null \
        -w "%{http_code}" http://127.0.0.1:8080/api/v1/version)
      [[ "$reply" == 401 ]]
    fi
    printf "{\"health\":\"%s\",\"health_http\":%s,\"reverb_http\":%s,\"migrations\":%s,\"endpoint_http\":%s}\n" \
      "$health" "$health_http" "$reverb_http" "$count" "$reply" \
      | tee "$EW_RUN_DIR/metrics.json"
  ' bash "$phase"
