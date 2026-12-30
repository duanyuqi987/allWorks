# P070 Firecrawl 自托管抓取复现

Ubuntu 22.04.5 x86_64，Docker Compose 5.8.1。API 镜像从锁定提交原版 Dockerfile 构建，包含 Node 22.23.5、Rust 原生扩展和 Go 转换库。浏览器和主机单测用 Node 24.15.0 与锁文件指定的 pnpm 11.4.0。仓库根许可证为 AGPL-3.0，输入是本地编写的两页合成 HTML。浏览器通过 Playwright 下载的 Chromium Headless Shell 160.0.8195.19 运行。

API 和数据依赖只接入专用的内部 Docker 网络，未发布宿主端口。浏览器子案例单独在网络命名空间的 127.0.0.1 上运行。两个案例都只请求各自的合成页面。API 案例使用官方基础 HTTP 引擎，浏览器案例独立检查 JavaScript 渲染。

## 复跑

~~~bash
cd /media/ps/lanyuebot/ThirdWorks/allWorks
bash tools/run-check.sh W38 P070 env 900 -- bash -ec '
  rev=$(git -C "$EW_REPO" rev-parse HEAD)
  docker build --build-arg "GIT_SHA=$rev" -t "allworks-p070-api:${rev:0:7}" "$EW_REPO/apps/api"
  docker pull redis@sha256:7c001f908c1ff6b7cb87fabf75dce17abea4de0f4a4a1e26d94a43a7c2a4ddb2
  docker pull rabbitmq@sha256:e582c0bc7766f3342496d8485efb5a1df782b5ce3886ad017e2eaae442311f69
  docker pull ghcr.io/firecrawl/nuq-postgres@sha256:c2e33ff3b8d462800132cb4d9d00ea0069fb046784a85b471293931386b35fc5
'
for component in api playwright-service-ts; do
  bash tools/run-check.sh W38 P070 env 540 -- bash "$PWD/projects/W38/P070/setup-component.sh" "$component"
done
bash tools/run-check.sh W38 P070 env 45 -- bash "$PWD/projects/W38/P070/copy-native-test-libs.sh"
bash tools/run-check.sh W38 P070 official 200 -- bash "$PWD/projects/W38/P070/run-api-case.sh"
bash tools/run-check.sh W38 P070 official 45 -- unshare --user --map-root-user --net --pid --fork --mount-proc --kill-child   bash "$PWD/projects/W38/P070/run-browser-case.sh"
bash tools/run-check.sh W38 P070 contract 45 -- unshare --user --map-root-user --net --pid --fork --mount-proc --kill-child   bash "$PWD/projects/W38/P070/run-browser-case.sh" invalid
bash tools/run-check.sh W38 P070 upstream-test 145 -- unshare --user --map-root-user --net --pid --fork --mount-proc --kill-child bash -ec '
  ip link set lo up
  rev=$(git -C "$EW_REPO" rev-parse HEAD)
  export COREPACK_HOME="$EW_ROOT/envs/P070/$rev/corepack" COREPACK_ENABLE_NETWORK=0 USE_GO_MARKDOWN_PARSER=true
  (cd "$EW_ROOT/cache/P070/$rev/api" && corepack pnpm run test:core --maxWorkers=4)
  (cd "$EW_ROOT/cache/P070/$rev/playwright-service-ts" && corepack pnpm test)
'
~~~

## 实跑记录

| 阶段 | 实跑结果 | 证据 |
| --- | --- | --- |
| API 部署 | 从指定提交构建 API，验证镜像内置 `BUILD_SHA` 和原生接口，Compose 内部网络无宿主映射 | [构建](../../../runs/W38/P070/20261230T022653Z-env.JCI0Qc/stderr.log) [源码标识](../../../runs/W38/P070/20261230T023316Z-env.GL74Hb/build-sha.txt) [网络验证](../../../runs/W38/P070/20261230T023134Z-env.n3AXK0/stdout.log) |
| 官方自托管案例 | Redis、RabbitMQ 与 NuQ PostgreSQL 联合启动，`POST /v2/scrape` 返回成功和 67 字符 Markdown，元数据 HTTP 200 | [返回值](../../../runs/W38/P070/20261230T023407Z-official.Jc6aEx/response.json) [镜像摘要](../../../runs/W38/P070/20261230T023407Z-official.Jc6aEx/images.lock) |
| 官方浏览器组件 | Chromium 健康端点成功，抓取返回 HTTP 200、293 字符 HTML，包含脚本填充的 DOM 标记 | [浏览器部署](../../../runs/W38/P070/20261230T022653Z-env.2yHpF2/stdout.log) [运行结果](../../../runs/W38/P070/20261230T023316Z-official.P3UehA/stdout.log) |
| 上游 API 核心测试 | 137 个文件通过，共 1808 项通过、1 项跳过 | [测试](../../../runs/W38/P070/20261230T023448Z-upstream-test.PSo2FV/stdout.log) |
| 上游浏览器测试 | 6 项通过 | [测试](../../../runs/W38/P070/20261230T022844Z-upstream-test.EH6gzy/stdout.log) |
| 课程断言 | 缺少 URL 的请求返回 HTTP 400 和 `URL is required` | [测试](../../../runs/W38/P070/20261230T023317Z-contract.w3F015/stdout.log) |

API 核心套件首次运行使用默认 JavaScript 后端，1807 项通过、1 项跳过、1 项因列表标记风格失败。上游 CI 指定 `USE_GO_MARKDOWN_PARSER=true`，复跑采用该设置。 [首次结果](../../../runs/W38/P070/20261230T023335Z-upstream-test.QskNoo/stdout.log) [官方工作流](https://github.com/firecrawl/firecrawl/blob/dc89231329ee47833ef13ef96e6f4bf87066a900/.github/workflows/test-api-core.yml#L23)
