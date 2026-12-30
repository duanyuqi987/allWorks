#!/usr/bin/env bash
set -euo pipefail
# 从同一提交的 API 镜像中取回上游测试需要的编译库。
rev=$(git -C "$EW_REPO" rev-parse HEAD)
image="allworks-p070-api:${rev:0:7}"
src="$EW_ROOT/cache/P070/$rev/api"
container=$(docker create --network none --cap-drop ALL "$image")
# 仅删除为复制库创建的空容器。
cleanup() {
    docker rm -v "$container" >/dev/null
}
trap cleanup EXIT
docker cp "$container:/app/BUILD_SHA" "$EW_RUN_DIR/build-sha.txt"
test "$(cat "$EW_RUN_DIR/build-sha.txt")" = "$rev"
docker cp "$container:/app/native/." "$src/native/"
docker cp "$container:/app/sharedLibs/go-html-to-md/libhtml-to-markdown.so" "$src/sharedLibs/go-html-to-md/"
find "$src/native" -maxdepth 1 -name '*.node' -exec sha256sum {} + > "$EW_RUN_DIR/inputs.sha256"
test -s "$EW_RUN_DIR/inputs.sha256"
cd "$src"
node -e 'const native = require("@mendable/firecrawl-rs"); if (typeof native.transformHtml !== "function") process.exit(1); console.log("native_binding_ready");'
