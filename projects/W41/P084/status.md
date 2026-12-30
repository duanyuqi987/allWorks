# W41 P084 逐仓验收

提交 `01e71093f862b7a76d83384433f7be3a955da06e`。 [上游仓库](https://github.com/mem0ai/mem0)

案例环境为 本地服务。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W41/P084/checkout.json) |
| 环境 | 通过 | [exit-code.txt](../../../runs/W41/P084/20261230T021012Z-env.apMFBn/exit-code.txt) · [argv.sh](../../../runs/W41/P084/20261230T021012Z-env.apMFBn/argv.sh) · [python.txt](../../../runs/W41/P084/20261230T021012Z-env.apMFBn/python.txt) |
| 源码分析 | 通过 | [source.md](../../../projects/W41/P084/source.md) |
| 官方案例 | 通过 | [exit-code.txt](../../../runs/W41/P084/20261230T060152Z-official.HGXFeD/exit-code.txt) · [argv.sh](../../../runs/W41/P084/20261230T060152Z-official.HGXFeD/argv.sh) · [metrics.json](../../../runs/W41/P084/20261230T060152Z-official.HGXFeD/metrics.json) |
| 上游测试 | 通过 | [exit-code.txt](../../../runs/W41/P084/20261230T021504Z-upstream-test.iIbh8D/exit-code.txt) · [argv.sh](../../../runs/W41/P084/20261230T021504Z-upstream-test.iIbh8D/argv.sh) · [stdout.log](../../../runs/W41/P084/20261230T021504Z-upstream-test.iIbh8D/stdout.log) |
| 课程自动化 | 通过 | [exit-code.txt](../../../runs/W41/P084/20261230T060221Z-contract.kO86pq/exit-code.txt) · [argv.sh](../../../runs/W41/P084/20261230T060221Z-contract.kO86pq/argv.sh) · [metrics.json](../../../runs/W41/P084/20261230T060221Z-contract.kO86pq/metrics.json) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P084 双用户隔离、更新和删除通过，冷启动验证删除 0 条、保留 1 条。26 项上游测试通过。
