# P083 Cognee 环境和复现

Ubuntu 22.04、Python 3.12，锁定 Cognee 及 Enola 0.5.11。较大的 LanceDB、LiteLLM 和 pylance 轮包依赖按公开发行摘要完成续传。官方 Ladybug 0.22.0 JSON 扩展装入隔离源码的上游预置目录，复跑留存 [扩展摘要](../../../runs/W41/P083/20261230T025627Z-env.Cnr82a/binaries.sha256)。数据库、索引和示例输入均由运行脚本限定到当前临时目录。[Ladybug 扩展说明](https://docs.ladybugdb.com/extensions/)

沿用官方 `code_graph_example.py` 的 Enola pipeline 和 `SearchType.CODE`，给定本轮创建的两个 Python 函数。搜索真实数据库得到两个指定符号，独立运行还导出含节点的 Mermaid 架构图。原始代码查询子套件 24 项通过。该路径不依赖 LLM 或向量模型，文档问答属于另一条路径。

```bash
bash projects/W41/P083/verify.sh official
bash projects/W41/P083/verify.sh upstream-test
bash projects/W41/P083/verify.sh contract
```

## 本次验收证据

| 阶段 | 命令 | 输出 | 退出码 |
| --- | --- | --- | --- |
| 环境 | [命令](../../../runs/W41/P083/20261230T025627Z-env.Cnr82a/argv.sh) | [输出](../../../runs/W41/P083/20261230T025627Z-env.Cnr82a/pip-freeze.txt) | [退出码](../../../runs/W41/P083/20261230T025627Z-env.Cnr82a/exit-code.txt) |
| 官方案例 | [命令](../../../runs/W41/P083/20261230T025628Z-official.4nEHDR/argv.sh) | [输出](../../../runs/W41/P083/20261230T025628Z-official.4nEHDR/metrics.json) | [退出码](../../../runs/W41/P083/20261230T025628Z-official.4nEHDR/exit-code.txt) |
| 上游测试 | [命令](../../../runs/W41/P083/20261230T025441Z-upstream-test.6UKHdr/argv.sh) | [输出](../../../runs/W41/P083/20261230T025441Z-upstream-test.6UKHdr/stdout.log) | [退出码](../../../runs/W41/P083/20261230T025441Z-upstream-test.6UKHdr/exit-code.txt) |
| 课程断言 | [命令](../../../runs/W41/P083/20261230T025817Z-contract.tPBHKk/argv.sh) | [输出](../../../runs/W41/P083/20261230T025817Z-contract.tPBHKk/metrics.json) | [退出码](../../../runs/W41/P083/20261230T025817Z-contract.tPBHKk/exit-code.txt) |
