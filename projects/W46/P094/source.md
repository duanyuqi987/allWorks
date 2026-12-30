# W46 P094 Coolify 源码导读

Coolify 是通过 SSH 管理目标服务器的自托管平台。测试锁定 `v4.7.13` 和提交 `cd400c4d1364390b203de10fed508b63a067990b`，发行镜像的 OCI revision 与提交一致。`app/` 实现 Laravel 服务和 Livewire 界面，`docker/production/` 定义镜像进程，`database/migrations/` 记录 PostgreSQL 状态结构。 [源码索引](source-index.md) · [版本与镜像锁](lock.json)

## 部署调用链

| 环节 | 输入、处理和输出 | 源码入口 |
| --- | --- | --- |
| 接收部署请求 | GitHub 事件携带仓库、分支和提交。Webhook 根据安装来源校验签名、查询可部署应用，再按服务器可用性、监听路径和提交跳过标记决定是否排队。REST、管理界面和回滚也汇入相同的排队函数。 | [Webhook 路由](../../../upstream/W46/P094-4.7.13/routes/webhooks.php) · [Github::normal](../../../upstream/W46/P094-4.7.13/app/Http/Controllers/Webhook/Github.php) · [部署 API](../../../upstream/W46/P094-4.7.13/app/Http/Controllers/Api/DeployController.php) |
| 记录并派发任务 | `queue_application_deployment()` 在事务中锁定应用与目标服务器，检查排队上限并识别相同提交的进行中任务。符合条件的部署写入队列记录，带着部署标识、提交和目标供 `ApplicationDeploymentJob` 执行。 | [排队与派发](../../../upstream/W46/P094-4.7.13/bootstrap/helpers/applications.php) · [ApplicationDeploymentQueue](../../../upstream/W46/P094-4.7.13/app/Models/ApplicationDeploymentQueue.php) |
| 构建和启动 | `ApplicationDeploymentJob::handle()` 先检查取消状态和服务器可用性，再按构建包配置走预制镜像、Dockerfile 或 Compose 等路径。远程执行器在目标服务器运行 Docker 命令。支持滚动更新时，任务先启动新容器，经健康检查和代理路由确认再替换旧容器。 | [ApplicationDeploymentJob](../../../upstream/W46/P094-4.7.13/app/Jobs/ApplicationDeploymentJob.php) · [ExecuteRemoteCommand](../../../upstream/W46/P094-4.7.13/app/Traits/ExecuteRemoteCommand.php) |
| 路由和日志 | 应用域名和端口生成容器代理标签，代理与应用容器需在约定的 Docker 网络可达。部署命令和输出经过日志脱敏再写入部署记录，Livewire 展示和导出时还会处理历史日志中的敏感值。 | [代理标签](../../../upstream/W46/P094-4.7.13/bootstrap/helpers/docker.php) · [StartProxy](../../../upstream/W46/P094-4.7.13/app/Actions/Proxy/StartProxy.php) · [日志写入](../../../upstream/W46/P094-4.7.13/app/Models/ApplicationDeploymentQueue.php) · [日志展示和导出](../../../upstream/W46/P094-4.7.13/app/Livewire/Project/Application/Deployment/Show.php) |
| 回滚 | `Rollback::rollbackImage()` 校验部署权限和目标提交。`GetRollbackImages` 从本地镜像、注册表和生产部署历史判断目标是否可用。通过后以 `rollback: true` 新建部署，仍沿用排队和任务执行链。 | [回滚组件](../../../upstream/W46/P094-4.7.13/app/Livewire/Project/Application/Rollback.php) · [可回滚镜像](../../../upstream/W46/P094-4.7.13/app/Actions/Application/GetRollbackImages.php) |

## 本次运行验证的源码入口

- 发行镜像通过 s6 启动迁移、初始化和 Reverb。`GET /api/health` 进入 `OtherController::healthcheck()`。控制器发现待迁移项时可返回 503，因此运行脚本还直接查询 PostgreSQL 的 `migrations` 表，并从 Reverb `/up` 读取独立的健康响应。 [生产进程定义](../../../upstream/W46/P094-4.7.13/docker/production/etc/s6-overlay/s6-rc.d) · [健康控制器](../../../upstream/W46/P094-4.7.13/app/Http/Controllers/Api/OtherController.php)
- `GET /api/v1/version` 位于 `auth:sanctum` 等中间件保护的路由组。本轮以无令牌请求验证 HTTP 401，覆盖未认证访问。 [API 路由](../../../upstream/W46/P094-4.7.13/routes/api.php)
- `ApplicationNetworkAliasesSyncTest.php` 中的 4 项检查在用例内构造数组与 `null`，验证逗号拼接和空值行为。实际模型把统一后的别名保存为 JSON，并给管理界面提供逗号拼接值。该组用例的覆盖限于转换表达式。 [上游别名单元测试](../../../upstream/W46/P094-4.7.13/tests/Unit/ApplicationNetworkAliasesSyncTest.php) · [Application 模型](../../../upstream/W46/P094-4.7.13/app/Models/Application.php)
- `ExtractYamlEnvironmentCommentsTest.php` 中的 22 项直接调用 `extractYamlEnvironmentComments()`，覆盖 Compose 环境变量的映射、列表和不同引号或多行值下的行尾注释提取。生产解析器会使用该函数取得注释信息。 [上游 YAML 单元测试](../../../upstream/W46/P094-4.7.13/tests/Unit/ExtractYamlEnvironmentCommentsTest.php) · [注释提取](../../../upstream/W46/P094-4.7.13/bootstrap/helpers/shared.php) · [Compose 解析器](../../../upstream/W46/P094-4.7.13/bootstrap/helpers/parsers.php)

本轮证据覆盖发行镜像启动、数据库迁移、两个健康端点、无令牌拒绝和上述两个上游单元测试文件。Webhook 到远程容器、代理的数据面以及回滚属于独立虚拟机上的后续验收。 [复跑与证据](reproduction.md)
