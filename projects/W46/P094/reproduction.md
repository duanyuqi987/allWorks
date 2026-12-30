# W46 P094 Coolify 复跑与实测结果

锁定 `v4.7.13`，提交 `cd400c4d1364390b203de10fed508b63a067990b`。本机为 Ubuntu 22.04.5 x86_64，Docker 29.10.1。应用试验使用原版发行镜像及本机 Docker 内网，PostgreSQL 14.25、Redis 8.12.2 作为按摘要锁定的本地依赖。上游安装 Compose 指定 PostgreSQL 15 和 Redis 7。 [版本与实际依赖](lock.json) · [上游 Compose](../../../upstream/W46/P094-4.7.13/docker-compose.yml)

## 执行命令

```bash
cd /media/ps/lanyuebot/ThirdWorks/allWorks
bash projects/W46/P094/verify.sh env
bash projects/W46/P094/verify.sh upstream-test
bash projects/W46/P094/verify.sh official
bash projects/W46/P094/verify.sh contract
```

`env` 可拉取固定发行镜像和签名 APK，并通过 Composer 锁下载开发依赖。上游开发依赖安装包含平台检查，跳过 Composer 生命周期脚本。私有镜像继承同一 PHP 8.4.29 环境，仅增加 `sockets.so` 及启用配置。签名包和扩展的 SHA-256 均在构建时检查，APK 签名由镜像内置的 Alpine 公钥验证。初始化成功后在 `envs/P094/<commit>/` 保存 APK、测试源码和本地测试镜像 ID。 [Dockerfile](test.Dockerfile) · [环境准备脚本](prepare-test.sh) · [Alpine 软件包索引](https://pkgs.alpinelinux.org/packages?arch=x86_64&branch=v3.24&name=php84-sockets)

`upstream-test` 先比对 Composer 锁及两份用例和 Git 提交的字节，再对只读源码副本运行原始 Pest 用例。容器使用 `--network none`，Pest 浏览器插件仍可通过容器回环接口分配测试端口。Composer 输出有其他上游测试辅助类的 PSR-4 警告，两份指定用例的退出码为 0。 [Composer 输出](../../../runs/W46/P094/20261230T055931Z-env.OtO8D1/stderr.log) · [Pest 输出](../../../runs/W46/P094/20261230T060038Z-upstream-test.ZP3vSR/stdout.log)

`official` 是原版 Coolify 镜像的本机启动检查。`contract` 创建另一组独立实例，在启动检查之后访问受保护的版本接口。容器只加入临时 Docker 内网，执行入口用 `docker exec` 访问容器内回环地址，无宿主对外监听端口。引导所需的临时密钥仅放在本轮容器卷，也不写入宿主 `authorized_keys`。应用和测试容器均无宿主 Docker socket、宿主 SSH 目录或根目录挂载。前台可用 Ctrl+C 停止，退出处理只回收本轮容器、临时密钥卷和网络。 [复跑入口](verify.sh)

## 2026-12-30 本地实测

时间为 UTC+08:00。每次运行记录实际命令、提交、退出码和原始日志。

| 时间 | 阶段与场景 | 结果 | 证据 |
| --- | --- | --- | --- |
| 13:59:12 | 发行镜像新实例，空 PostgreSQL 数据库 | `/api/health` 和 Reverb `/up` 均返回 HTTP 200。数据库应用 535 项迁移。 | [命令](../../../runs/W46/P094/20261230T055912Z-official.N7XjzU/argv.sh) · [指标](../../../runs/W46/P094/20261230T055912Z-official.N7XjzU/metrics.json) · [退出码](../../../runs/W46/P094/20261230T055912Z-official.N7XjzU/exit-code.txt) |
| 13:59:30 | 独立二次启动，受保护 API 的无令牌请求 | 两个健康端点 HTTP 200，535 项迁移，`/api/v1/version` 返回 HTTP 401。 | [命令](../../../runs/W46/P094/20261230T055930Z-contract.4nPxKw/argv.sh) · [指标](../../../runs/W46/P094/20261230T055930Z-contract.4nPxKw/metrics.json) · [退出码](../../../runs/W46/P094/20261230T055930Z-contract.4nPxKw/exit-code.txt) |
| 13:59:31 | 构建测试镜像、安装锁定依赖和检查 PHP 平台 | Composer 安装 239 个依赖，`ext-sockets` 平台检查与实际监听套接字均通过。 | [命令](../../../runs/W46/P094/20261230T055931Z-env.OtO8D1/argv.sh) · [平台检查](../../../runs/W46/P094/20261230T055931Z-env.OtO8D1/stdout.log) · [退出码](../../../runs/W46/P094/20261230T055931Z-env.OtO8D1/exit-code.txt) |
| 14:00:38 | 原始 Pest 文件，网络别名和 YAML 注释 | 26 项通过，共 34 条断言。 | [命令](../../../runs/W46/P094/20261230T060038Z-upstream-test.ZP3vSR/argv.sh) · [用例输出](../../../runs/W46/P094/20261230T060038Z-upstream-test.ZP3vSR/stdout.log) · [退出码](../../../runs/W46/P094/20261230T060038Z-upstream-test.ZP3vSR/exit-code.txt) |

生产镜像初次执行 Pest 时，浏览器插件调用 `socket_create_listen()` 失败。编译扩展的尝试卡在 Alpine 工具包下载，`docker-php-ext-enable` 也会查询软件包索引。当前复跑从签名发行包提取匹配模块并直接写入 PHP 配置，构建扩展层的命令可以在无网 Docker 构建步骤中运行。 [首次 Pest 错误](../../../runs/W46/P094/20261230T030156Z-upstream-test.OqfaLw/stdout.log) · [编译尝试](../../../runs/W46/P094/20261230T030304Z-build.zpVKpW/stderr.log) · [启用命令排障](../../../runs/W46/P094/20261230T055837Z-env.7CzN1y/stderr.log)

## 完整课程案例待验收

完整首个应用部署、代理访问和回滚尚需一台单独获授权的测试虚拟机。官方首个应用指南使用 `nginx:alpine`、容器端口 `80` 和已运行的代理。进入获批虚拟机后，先按锁定版本安装 Coolify，跟踪首个应用的部署标识、健康状态和代理 HTTP 响应。回滚练习应使用可区分、可通过对应应用回滚路径选择的两个已部署版本，记录回滚前后的镜像、HTTP 业务标识和部署状态。 [Coolify 自托管安装](https://coolify.io/docs/start-with-self-hosted) · [官方首个应用指南](https://coolify.io/docs/deploy-your-first-app) · [回滚实现](../../../upstream/W46/P094-4.7.13/app/Livewire/Project/Application/Rollback.php)
