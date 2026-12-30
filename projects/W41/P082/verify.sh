#!/usr/bin/env bash
set -euo pipefail
phase=${1:-official}
case "$phase" in
    official|contract|upstream-test) ;;
    *) exit 2 ;;
esac
root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../../.." && pwd -P)
bash "$root/tools/run-check.sh" W41 P082 "$phase" 230 -- bash -euc '
    python="$EW_ROOT/envs/P082/$(git -C "$EW_REPO" rev-parse HEAD)/bin/python"
    unset HTTP_PROXY HTTPS_PROXY ALL_PROXY http_proxy https_proxy all_proxy
    export OPENAI_API_KEY=local-unused OPENAI_BASE_URL=http://127.0.0.1:9/v1
    export GRAPHITI_TELEMETRY_ENABLED=false EMBEDDING_DIM=10
    if [[ "$1" == upstream-test ]]; then
      cd "$EW_REPO"
      exec "$python" -m pytest -o addopts="" -p no:cacheprovider -q \
        tests/driver/test_falkordb_driver.py tests/driver/test_falkordb_ops_routing.py
    fi
    image=falkordb/falkordb@sha256:a3eb21e98edac51416f34ef149dd7fc449d74bfe0cbfba40d46018a79e9a925d
    label=${EW_RUN_DIR##*.}
    network=allworks-p082-$label
    container=allworks-p082-db-$label
    docker network create --internal "$network"
    trap "docker logs $container > \"$EW_RUN_DIR/falkor.log\" 2>&1 || true; docker rm -f -v $container >/dev/null 2>&1 || true; docker network rm $network >/dev/null" EXIT
    docker run --detach --name "$container" --network "$network" \
      --memory 1g --cpus 3 "$image"
    for attempt in {1..30}; do
      [[ $(docker exec "$container" redis-cli ping 2>/dev/null) == PONG ]] && break
      sleep .5
    done
    address=$(docker inspect --format "{{range .NetworkSettings.Networks}}{{.IPAddress}}{{end}}" "$container")
    [[ -n "$address" ]]
    "$python" "$EW_ROOT/projects/W41/P082/graph_case.py" "$address" "$1"
  ' bash "$phase"
