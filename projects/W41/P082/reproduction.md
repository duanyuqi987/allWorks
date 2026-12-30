# P082 Graphiti 环境和复现

Ubuntu 22.04、Python 3.12，运行锁定 Python 源码和官方 FalkorDB 6.4.1 镜像。镜像摘要为 `sha256:a3eb21e98edac51416f34ef149dd7fc449d74bfe0cbfba40d46018a79e9a925d`，运行使用独立 Docker 内网、独立数据卷且无公开端口。

使用官方 FalkorDB 的索引、写入和检索路径。课程提供两个设备分组的显式三元组、自定义十维固定嵌入和已知事实时间，避免在该用例中调用模型抽取。目标分组查到 1 条相机关系，未知分组得到 0 条。原始 FalkorDB 驱动子套件 37 项通过、9 项由上游跳过。自动从自然语言提取实体、关系和时间属于另一类案例。

最初容器内部网络不允许发布端口，复跑改用该临时网桥的容器地址。锁定 SDK 的检索结果由 `SearchResults.edges` 提供。结束前等待克隆驱动的索引任务完成，最终两次运行标准错误为空。

```bash
bash projects/W41/P082/verify.sh official
bash projects/W41/P082/verify.sh upstream-test
bash projects/W41/P082/verify.sh contract
```

## 本次验收证据

| 阶段 | 命令 | 输出 | 退出码 |
| --- | --- | --- | --- |
| 环境 | [命令](../../../runs/W41/P082/20261230T021012Z-env.l6mZNd/argv.sh) | [输出](../../../runs/W41/P082/20261230T021012Z-env.l6mZNd/python.txt) | [退出码](../../../runs/W41/P082/20261230T021012Z-env.l6mZNd/exit-code.txt) |
| 官方案例 | [命令](../../../runs/W41/P082/20261230T024817Z-official.z4dkyO/argv.sh) | [输出](../../../runs/W41/P082/20261230T024817Z-official.z4dkyO/metrics.json) | [退出码](../../../runs/W41/P082/20261230T024817Z-official.z4dkyO/exit-code.txt) |
| 上游测试 | [命令](../../../runs/W41/P082/20261230T024016Z-upstream-test.yyfUfR/argv.sh) | [输出](../../../runs/W41/P082/20261230T024016Z-upstream-test.yyfUfR/stdout.log) | [退出码](../../../runs/W41/P082/20261230T024016Z-upstream-test.yyfUfR/exit-code.txt) |
| 课程断言 | [命令](../../../runs/W41/P082/20261230T024819Z-contract.RkfNXl/argv.sh) | [输出](../../../runs/W41/P082/20261230T024819Z-contract.RkfNXl/metrics.json) | [退出码](../../../runs/W41/P082/20261230T024819Z-contract.RkfNXl/exit-code.txt) |
