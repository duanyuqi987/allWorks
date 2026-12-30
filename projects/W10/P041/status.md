# W10 P041 逐仓验收

提交 `f5209afc300cec36239a7ac992263f36847bbba0`。 [上游仓库](https://github.com/naver/mast3r)

案例环境为 CPU。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W10/P041/checkout.json) |
| 环境 | 通过 | [exit-code.txt](../../../runs/W10/P041/20261230T013424Z-env.uUm3k8/exit-code.txt) · [pip-freeze.txt](../../../runs/W10/P041/20261230T013424Z-env.uUm3k8/pip-freeze.txt) |
| 源码分析 | 通过 | [source.md](../../../projects/W10/P041/source.md) |
| 官方案例 | 通过 | [exit-code.txt](../../../runs/W10/P041/20261230T021057Z-official.F0gV55/exit-code.txt) · [metrics.json](../../../runs/W10/P041/20261230T021057Z-official.F0gV55/metrics.json) · [inputs.sha256](../../../runs/W10/P041/20261230T021057Z-official.F0gV55/inputs.sha256) |
| 上游测试 | 无独立测试 | [source.md](../../../projects/W10/P041/source.md) |
| 课程自动化 | 通过 | [exit-code.txt](../../../runs/W10/P041/20261230T021130Z-contract.HZ6MqD/exit-code.txt) · [metrics.json](../../../runs/W10/P041/20261230T021130Z-contract.HZ6MqD/metrics.json) · [stdout.log](../../../runs/W10/P041/20261230T021130Z-contract.HZ6MqD/stdout.log) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P041 官方 Chateau 图像对得到 1009 对匹配，RANSAC 验证 966 个内点。独立复跑匹配档案逐字节一致，课程未知距离测试通过。
