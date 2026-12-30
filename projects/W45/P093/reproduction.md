# P093 Trigger.dev Redis Worker 与 SDK 本地复现

Ubuntu 22.04.5 x86_64，Node 24.15.0、锁定 pnpm 10.33.2，成功生成 Prisma 6.14.0 客户端并构建 Core、SDK。上游仓库许可证为 Apache-2.0，公开的 SDK 和 Redis Worker 包声明 MIT。Redis 任务输入是 1 至 4 的合成整数，部署测试使用每次独立生成的凭据。

Redis Worker 案例运行官方 4.9.9 发布包，使用私有 Docker 网络、临时 Redis 执行和固定 Node 容器运行时。任务端口没有发布到宿主，完成后删除本次测试的容器和网络。SDK 文档片段在独立的网络命名空间内验证。

~~~bash
cd /media/ps/lanyuebot/ThirdWorks/allWorks
bash tools/run-check.sh W45 P093 env 400 -- bash "$PWD/projects/W45/P093/setup-sdk.sh"
bash tools/run-check.sh W45 P093 build 280 -- bash -ec '
  rev=$(git -C "$EW_REPO" rev-parse HEAD)
  export COREPACK_HOME="$EW_ROOT/envs/P093/$rev/corepack" COREPACK_ENABLE_DOWNLOAD_PROMPT=0
  cd "$EW_ROOT/cache/P093/$rev"
  corepack pnpm --filter "@trigger.dev/database" run generate
  corepack pnpm --filter "@trigger.dev/database" run build
  corepack pnpm --filter "@trigger.dev/core" run build
  corepack pnpm --filter "@trigger.dev/sdk" run build
'
for component in cli queue; do
  bash tools/run-check.sh W45 P093 env 350 -- bash "$PWD/projects/W45/P093/setup-release.sh" "$component"
done
bash tools/run-check.sh W45 P093 official 90 -- bash "$PWD/projects/W45/P093/run-queue-case.sh"
bash tools/run-check.sh W45 P093 contract 40 -- unshare --user --map-root-user --net --kill-child   bash "$PWD/projects/W45/P093/run-sdk-case.sh"
~~~

CLI 可执行文件 `trigger` 的实测版本为 4.9.9。 [版本](../../../runs/W45/P093/20261230T024126Z-env.r5ozPP/stdout.log)

| 阶段 | 实跑结果 | 证据 |
| --- | --- | --- |
| 源码和运行环境 | 工作区安装 650 个依赖，Prisma、Core 和 SDK 构建成功，发布包 Worker 导入成功 | [依赖](../../../runs/W45/P093/20261230T023721Z-env.L4hre4/stdout.log) [构建](../../../runs/W45/P093/20261230T024126Z-build.ZdriJT/stdout.log) [Worker](../../../runs/W45/P093/20261230T023940Z-env.KCAvEm/stdout.log) |
| Redis Worker 案例 | 四个任务完成并得到 1、4、9、16。第 3 项注入一次失败，第二次实际成功。剩余队列数为 0 | [日志](../../../runs/W45/P093/20261230T024040Z-official.5qg9rr/stdout.log) [摘要](../../../runs/W45/P093/20261230T024040Z-official.5qg9rr/inputs.sha256) |
| SDK 课程断言 | 首次请求成功返回文档中的对象。脱离任务运行器触发等待时，SDK 抛出边界错误 | [日志](../../../runs/W45/P093/20261230T024340Z-contract.F3H94B/stdout.log) |
| SDK 官方测试 | 290 个文件通过，4134 个用例通过，4 个为上游已标记的预期失败，67 个跳过 | [全量测试](../../../runs/W45/P093/20261230T024340Z-upstream-test.0PFibl/stdout.log) |
| Core 官方测试 | CPU 范围 114 个文件、1592 个用例通过。全量试跑另有两个 OpenTelemetry 文件因内部 run-ops 数据库包未构建而在加载阶段失败。两文件还要求真实 Collector 容器 | [CPU 范围](../../../runs/W45/P093/20261230T024551Z-upstream-test.HjMMZv/stdout.log) [全量日志](../../../runs/W45/P093/20261230T024340Z-upstream-test.ZTGh5M/stdout.log) |
| Web 控制面 | 官方 Compose 的隔离配置校验通过。ClickHouse 26.2 与 Alpine 备选镜像获取均超时。官方 Web Alpine 镜像的 254 MiB 层重试仍超时，启动未到健康检查 | [ClickHouse 下载](../../../runs/W45/P093/20261230T023721Z-env.xwPppq/stdout.log) [Web 镜像下载](../../../runs/W45/P093/20261230T023803Z-env.iSmDM9/stdout.log) [ClickHouse 备选](../../../runs/W45/P093/20261230T024413Z-env.IqrjhA/stdout.log) [Web 重试](../../../runs/W45/P093/20261230T024551Z-env.v3AsrT/stdout.log) [启动日志](../../../runs/W45/P093/20261230T024413Z-official.nfBj37/compose-up.log) |

正式 Supervisor 的官方 Compose 依赖宿主 Docker Socket Proxy。当前已验证 Redis 后台任务与 SDK 运行边界，完整容器 Supervisor 任务仍待独立方案验收。 [官方自托管](https://github.com/triggerdotdev/trigger.dev/blob/33ff850594f22d5bb0303c45cc9a5be500c6e039/docs/self-hosting/docker.mdx#L99)
