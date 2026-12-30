# P132 环境

ROS 使用 Ubuntu 22.04.5 上的系统 Python 3.10.12 与 ROS 2 Humble。官方 rosbridge、rosapi 和接口包的同族版本为 2.0.8。9 个 Debian 包根据本机 APT 索引核对大小和 SHA-256，解压到 P132 的私有前缀。系统 Humble 库以只读方式使用。 [Debian 版本锁](../../labs/P132/ros-debs.lock) [下载与校验](../../runs/W61/P132/20261230T071906Z-build.gZiKm1/stdout.log)

MCP 使用 Python 3.12.13。依赖计划采用固定提交的 `uv.lock`，FastMCP 2.13.0、MCP 1.19.0，Linux CPython 3.12 的 wheel 使用上游锁的 URL 和摘要。MCP 进程通过 WebSocket 读取 ROS，两个 Python ABI 无需在同一个进程中混用。 [上游锁](https://github.com/robotmcp/ros-mcp-server/blob/476591ac058f58cae810cc775e50b51f8d3d757c/uv.lock) [本机构建依赖锁](../../labs/P132/wheels.lock)

实验命名空间只有回环接口，共享内存由单独挂载的 tmpfs 提供，DDS 使用本机范围和域 72。rosbridge 仅监听 `127.0.0.1:9090`，MCP 服务走 stdio。合成发布节点产生 `DiagnosticArray`。 [网络与 PID 命名空间](../../runs/W61/P132/20261230T072329Z-env.KWyMpu/isolation.txt) [监听](../../runs/W61/P132/20261230T072329Z-env.KWyMpu/listeners.txt) [合成 ROS 图就绪](../../runs/W61/P132/20261230T072329Z-env.KWyMpu/ros-readiness.json)

最终按上游锁验证并离线安装了 85 个 Python wheel，`pip check` 报告依赖闭合。光学采集、外部 MCP 传输和真实机器人连接均在本次用例范围之外。 [发行包获取](../../runs/W61/P132/20261230T072141Z-build.pmdrGi/stdout.log) [安装](../../runs/W61/P132/20261230T072511Z-build.nzaZKC/stdout.log) [依赖检查](../../runs/W61/P132/20261230T072605Z-env.PiYGNn/stdout.log) [运行锁](../../envs/P132/runtime.lock.json)
