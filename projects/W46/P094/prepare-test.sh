#!/usr/bin/env bash
set -euo pipefail

project=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)
release=ghcr.io/coollabsio/coolify@sha256:2a6d994513284cae8b5d8a07ae02f981d78fd286e096a0157a2fd38e482191f4
commit=$(git -C "$EW_REPO" rev-parse HEAD)
environment="$EW_ROOT/envs/P094/$commit"
test_source="$environment/pest-source"
apk=php84-sockets-8.4.29-r0.apk
context="$EW_RUN_DIR/image-context"
uid_gid="$(id -u):$(id -g)"

# 在已锁定的发行镜像上增加经过 Alpine 签名验证的单个扩展。
build_test_image() {
    docker image inspect "$release" >/dev/null 2>&1 || docker pull "$release"
    revision=$(docker image inspect --format '{{index .Config.Labels "org.opencontainers.image.revision"}}' "$release")
    [[ "$revision" == "$commit" ]]
    [[ $(docker image inspect --format '{{.Architecture}}' "$release") == amd64 ]]
    printf 'Coolify release=%s\nOCI revision=%s\n' "$release" "$revision"
    mkdir -- "$context"
    if [[ -f "$environment/$apk" ]]; then
        cp -- "$environment/$apk" "$context/$apk"
    else
        curl --proto '=https' --fail --silent --show-error --retry 2 --max-time 30 \
            --output "$context/$apk" "https://dl-cdn.alpinelinux.org/alpine/v3.24/community/x86_64/$apk"
    fi
    sha256sum "$context/$apk"
    DOCKER_BUILDKIT=1 docker build --network none --progress plain \
        --iidfile "$EW_RUN_DIR/test-image.id" --tag allworks-p094-php84-sockets:4.7.13 \
        --file "$project/test.Dockerfile" "$context"
    if [[ ! -f "$environment/$apk" ]]; then
        install -m 0644 -- "$context/$apk" "$environment/$apk"
    fi
}

# 在独立源码副本内按照 Composer 锁安装开发依赖。
install_dev_dependencies() {
    local stage cache="$environment/source/.composer-cache/cache"
    stage=$(mktemp -d "$environment/.pest-source.XXXXXX")
    trap 'rm -rf -- "${stage:-}"' EXIT
    mkdir -p -- "$cache"
    git -C "$EW_REPO" archive "$commit" | tar -xf - -C "$stage"
    docker run --rm --user "$uid_gid" --memory 1500m --cpus 3 \
        --mount "type=bind,src=$stage,dst=/workspace" --mount "type=bind,src=$cache,dst=/composer-cache" \
        --workdir /workspace -e COMPOSER_HOME=/tmp/p094-composer -e COMPOSER_CACHE_DIR=/composer-cache \
        -e COMPOSER_ROOT_VERSION=4.7.13 --entrypoint composer "$test_image" \
        install --no-interaction --prefer-dist --no-scripts
    git -C "$EW_REPO" show "$commit:composer.lock" | cmp -s - "$stage/composer.lock"
    mv -T -- "$stage" "$test_source"
    trap - EXIT
}

# 检查真实监听套接字、已安装依赖的 PHP 平台要求和锁文件。
verify_test_environment() {
    sha256sum "$test_source/composer.lock"
    docker run --rm --network none --user "$uid_gid" --entrypoint php "$test_image" -r '
        $socket = socket_create_listen(0, 1);
        if ($socket === false) { exit(1); }
        socket_close($socket);
        printf("PHP %s; Sockets Support enabled; socket_create_listen OK\n", PHP_VERSION);
    '
    docker run --rm --network none --user "$uid_gid" --workdir /workspace \
        --mount "type=bind,src=$test_source,dst=/workspace,readonly" \
        -e COMPOSER_HOME=/tmp/p094-composer --entrypoint composer "$test_image" check-platform-reqs
}

mkdir -p -- "$environment"
exec 9>"$environment/.prepare-tests.lock"
flock 9
build_test_image
test_image=$(< "$EW_RUN_DIR/test-image.id")
printf 'Test image=%s\n' "$test_image"
if [[ ! -d "$test_source" ]]; then
    install_dev_dependencies
fi
verify_test_environment
install -m 0644 -- "$EW_RUN_DIR/test-image.id" "$environment/.test-image.id.pending"
mv -T -- "$environment/.test-image.id.pending" "$environment/test-image.id"
