# W45 P093 逐仓验收

提交 `33ff850594f22d5bb0303c45cc9a5be500c6e039`。 [上游仓库](https://github.com/triggerdotdev/trigger.dev)

案例环境为 本地服务。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W45/P093/checkout.json) |
| 环境 | 通过 | [exit-code.txt](../../../runs/W45/P093/20261230T024126Z-build.ZdriJT/exit-code.txt) · [argv.sh](../../../runs/W45/P093/20261230T024126Z-build.ZdriJT/argv.sh) · [stdout.log](../../../runs/W45/P093/20261230T024126Z-build.ZdriJT/stdout.log) · [stderr.log](../../../runs/W45/P093/20261230T024126Z-build.ZdriJT/stderr.log) · [exit-code.txt](../../../runs/W45/P093/20261230T024625Z-env.zF66NJ/exit-code.txt) · [argv.sh](../../../runs/W45/P093/20261230T024625Z-env.zF66NJ/argv.sh) · [stdout.log](../../../runs/W45/P093/20261230T024625Z-env.zF66NJ/stdout.log) · [exit-code.txt](../../../runs/W45/P093/20261230T024621Z-env.yZEJda/exit-code.txt) · [argv.sh](../../../runs/W45/P093/20261230T024621Z-env.yZEJda/argv.sh) · [stdout.log](../../../runs/W45/P093/20261230T024621Z-env.yZEJda/stdout.log) |
| 源码分析 | 通过 | [source.md](../../../projects/W45/P093/source.md) |
| 官方案例 | 通过 | [exit-code.txt](../../../runs/W45/P093/20261230T024040Z-official.5qg9rr/exit-code.txt) · [argv.sh](../../../runs/W45/P093/20261230T024040Z-official.5qg9rr/argv.sh) · [stdout.log](../../../runs/W45/P093/20261230T024040Z-official.5qg9rr/stdout.log) · [stderr.log](../../../runs/W45/P093/20261230T024040Z-official.5qg9rr/stderr.log) |
| 上游测试 | 通过 | [exit-code.txt](../../../runs/W45/P093/20261230T024340Z-upstream-test.0PFibl/exit-code.txt) · [argv.sh](../../../runs/W45/P093/20261230T024340Z-upstream-test.0PFibl/argv.sh) · [stdout.log](../../../runs/W45/P093/20261230T024340Z-upstream-test.0PFibl/stdout.log) · [exit-code.txt](../../../runs/W45/P093/20261230T024551Z-upstream-test.HjMMZv/exit-code.txt) · [argv.sh](../../../runs/W45/P093/20261230T024551Z-upstream-test.HjMMZv/argv.sh) · [stdout.log](../../../runs/W45/P093/20261230T024551Z-upstream-test.HjMMZv/stdout.log) · [stderr.log](../../../runs/W45/P093/20261230T024551Z-upstream-test.HjMMZv/stderr.log) |
| 课程自动化 | 通过 | [exit-code.txt](../../../runs/W45/P093/20261230T024340Z-contract.F3H94B/exit-code.txt) · [argv.sh](../../../runs/W45/P093/20261230T024340Z-contract.F3H94B/argv.sh) · [stdout.log](../../../runs/W45/P093/20261230T024340Z-contract.F3H94B/stdout.log) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P093 真实 Redis Worker 执行四个合成任务，故障项二次才成功，队列清空。固定源码构建 Core 和 SDK，SDK 4134 项通过、Core CPU 1592 项通过。
- P093 完整 Web 与 Supervisor 部署尚待复测。ClickHouse 和 Web 官方镜像的首轮下载超时，官方 Supervisor 需要宿主 Docker Socket Proxy。
- P093 Core 全量中有两个需内部 run-ops 数据库和 Collector 容器的文件未执行成功。
